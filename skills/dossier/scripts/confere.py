#!/usr/bin/env python3
"""confere.py · conferência do vídeo pronto antes de mostrar ou subir.

Uso:
  python3 confere.py final.mp4                      tudo: folha, imagem parada, quadros repetidos, loudness
  python3 confere.py final.mp4 --cada 30            folha de contato com 1 quadro a cada 30 s
  python3 confere.py final.mp4 --abertura 30        mais uma folha dos primeiros 30 s, 2 quadros por segundo
  python3 confere.py final.mp4 --so loud

Mede:
  folha       <nome>_folha.jpg, grade com o tempo de cada quadro
  parado      freezedetect: trecho com a imagem parada por mais de --parado s (padrão 2)
  repetidos   mpdecimate: proporção de quadros que repetem o anterior, e os trechos longos
  loud        ebur128: loudness integrado e pico real. Alvo: -15 LUFS (±1) e pico até -2 dBTP

Grava <nome>_confere.json e sai com 1 se algo passou do limite.
"""
import argparse, json, pathlib, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont


def duracao(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', str(f)]).decode().strip())


def filtro(f, vf=None, af=None):
    cmd = ['ffmpeg', '-hide_banner', '-nostdin', '-nostats', '-i', str(f)]
    cmd += ['-vf', vf, '-an'] if vf else ['-af', af, '-vn']
    cmd += ['-f', 'null', '-']
    return subprocess.run(cmd, capture_output=True, text=True).stderr


def folha(f, saida, tempos, cols=6, tw=320):
    imgs = []
    for t in tempos:
        r = subprocess.run(['ffmpeg', '-v', 'error', '-nostdin', '-ss', f'{t:.3f}', '-i', str(f), '-frames:v', '1',
                            '-vf', f'scale={tw}:-2', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True)
        if r.stdout:
            from io import BytesIO
            imgs.append((t, Image.open(BytesIO(r.stdout)).convert('RGB')))
    if not imgs:
        return None
    th = imgs[0][1].height
    linhas = (len(imgs) + cols - 1) // cols
    img = Image.new('RGB', (cols * tw, linhas * (th + 16)), (12, 12, 12))
    d = ImageDraw.Draw(img)
    fonte = ImageFont.load_default()
    for k, (t, im) in enumerate(imgs):
        x, y = (k % cols) * tw, (k // cols) * (th + 16)
        img.paste(im, (x, y + 16))
        d.text((x + 4, y + 2), f'{int(t // 60)}:{t % 60:05.2f}', fill=(255, 210, 0), font=fonte)
    img.save(saida, quality=85)
    return str(saida)


def parado(f, minimo):
    log = filtro(f, vf=f'freezedetect=n=-60dB:d={minimo}')
    ini = [float(x) for x in re.findall(r'freeze_start: ([\d.]+)', log)]
    fim = [float(x) for x in re.findall(r'freeze_end: ([\d.]+)', log)]
    return [[round(a, 2), round(b, 2) if b else None] for a, b in zip(ini, fim + [None] * (len(ini) - len(fim)))]


def repetidos(f, fps):
    log = filtro(f, vf='mpdecimate,showinfo')
    pts = [float(x) for x in re.findall(r'pts_time:([\d.]+)', log)]
    total = duracao(f) * fps
    longos = [[round(a, 2), round(b, 2)] for a, b in zip(pts, pts[1:]) if b - a > 1.0]
    return dict(quadros_unicos=len(pts), quadros_total=int(total),
                repetidos_pct=round(100 * (1 - len(pts) / total), 1) if total else None, trechos_sem_mudanca=longos)


def loud(f):
    log = filtro(f, af='ebur128=peak=true')
    resumo = log[log.rfind('Summary:'):]
    i = re.search(r'I:\s+(-?[\d.]+) LUFS', resumo)
    lra = re.search(r'LRA:\s+([\d.]+) LU', resumo)
    pk = re.search(r'Peak:\s+(-?[\d.]+|-inf) dBFS', resumo)
    num = lambda m: float(m.group(1)) if m and m.group(1) != '-inf' else None
    return dict(lufs=num(i), lra=num(lra), pico_dbtp=num(pk))


def fps_de(f):
    r = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate',
                                 '-of', 'csv=p=0', str(f)]).decode().strip().strip(',')
    a, _, b = r.partition('/')
    return float(a) / float(b or 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('video')
    ap.add_argument('--cada', type=float, default=30)
    ap.add_argument('--abertura', type=float, default=0, help='segundos iniciais em folha própria, 2 por segundo')
    ap.add_argument('--parado', type=float, default=2.0)
    ap.add_argument('--lufs', type=float, default=-15.0)
    ap.add_argument('--pico', type=float, default=-2.0)
    ap.add_argument('--so', nargs='*', choices=['folha', 'parado', 'repetidos', 'loud'])
    a = ap.parse_args()
    f = pathlib.Path(a.video)
    quer = set(a.so or ['folha', 'parado', 'repetidos', 'loud'])
    dur = duracao(f)
    base = f.with_suffix('')
    out, alertas = dict(arquivo=f.name, duracao=round(dur, 2)), []
    tem_video = 'video' in subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type',
                                                     '-of', 'csv=p=0', str(f)]).decode()
    if tem_video and 'folha' in quer:
        n = max(1, int(dur // a.cada) + 1)
        out['folha'] = folha(f, f'{base}_folha.jpg', [min(i * a.cada + .5, dur - .1) for i in range(n)])
        if a.abertura:
            out['folha_abertura'] = folha(f, f'{base}_abertura.jpg', [i / 2 for i in range(int(min(a.abertura, dur) * 2))], cols=10, tw=192)
        print('folha', out['folha'], out.get('folha_abertura', ''))
    if tem_video and 'parado' in quer:
        out['parado'] = parado(f, a.parado)
        print(f"parado (> {a.parado} s):", out['parado'] or 'nenhum')
        if out['parado']:
            alertas.append(f"{len(out['parado'])} trechos com imagem parada")
    if tem_video and 'repetidos' in quer:
        out['repetidos'] = repetidos(f, fps_de(f))
        r = out['repetidos']
        print(f"repetidos: {r['repetidos_pct']}% dos quadros | trechos sem mudança > 1 s: {r['trechos_sem_mudanca'] or 'nenhum'}")
        if r['trechos_sem_mudanca']:
            alertas.append(f"{len(r['trechos_sem_mudanca'])} trechos sem mudança acima de 1 s")
    if 'loud' in quer:
        out['loud'] = L = loud(f)
        print(f"loudness: {L['lufs']} LUFS | LRA {L['lra']} LU | pico {L['pico_dbtp']} dBTP  (alvo {a.lufs} ±1, pico ≤ {a.pico})")
        if L['lufs'] is not None and abs(L['lufs'] - a.lufs) > 1:
            alertas.append(f"loudness {L['lufs']} fora de {a.lufs} ±1")
        if L['pico_dbtp'] is not None and L['pico_dbtp'] > a.pico:
            alertas.append(f"pico {L['pico_dbtp']} acima de {a.pico} dBTP")
    out['alertas'] = alertas
    pathlib.Path(f'{base}_confere.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print('ALERTAS:\n  ' + '\n  '.join(alertas) if alertas else 'sem alertas')
    sys.exit(1 if alertas else 0)


if __name__ == '__main__':
    main()
