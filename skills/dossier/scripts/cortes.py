#!/usr/bin/env python3
"""cortes.py · tira cortes de trailer em sequência de JPGs a 12 qps, stills sem tarja e a folha de quadros.

Uso:
  python3 cortes.py lista.txt                        corta tudo da lista
  python3 cortes.py lista.txt --folha                corta e faz a folha de quadros de cada corte
  python3 cortes.py lista.txt --so drno1 ge2 --refaz refaz só estes
  python3 cortes.py --um drno1 1962_trailer 61.5 3   um corte sem lista
  python3 cortes.py --um bjb cena_drno 81.6 4.2 --real
  python3 cortes.py --um rosto 1962_trailer 61.5 --still

lista.txt, uma linha por corte (# comenta):
  <nome> <arquivo> <t> <duração> [real] [maior] [inverte] [fixa] [recorte=x,y,l,a]
  drno1      1962_trailer   61.5  3
  bjb        cena_drno      81.6  4.2  real
  dadsome    cena_dad       40.9  2.3  real fixa inverte recorte=.03,.08,.94,.9
Também aceita JSON: [{"nome":..., "arquivo":..., "t":..., "dur":..., "real":true, ...}].

Modos:
  padrão   acha o plano que contém t (diferença média entre quadros vizinhos), tira um quadro
           de cada borda, limita à duração, tira as tarjas e recorta para 16:9.
  real     trecho que toca em velocidade real a partir de t. A duração é a da cena + 0,35 s
           (com "fixa", a duração vale como está). "maior" fica só com o plano mais longo.
  still    um JPG do instante t, sem tarja, em <stills>/<nome>.jpg.
  recorte  frações x,y,largura,altura aplicadas depois da tarja (tarja de notícia, logo).

Saída: <saida>/<nome>/001.jpg ... e <saida>/_cortes.json com [arquivo, inicio, duracao, quadros, altura].
Folha: <folhas>/<nome>.jpg (grade de 6 colunas, tempo da fonte em cada quadro) e <folhas>/_folhas.json
com os intervalos escuros (brilho médio abaixo de 20/255). --ocr lê texto no quadro com tesseract.
"""
import argparse, io, json, os, pathlib, shutil, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FPS = 12


def ff(*a, saida=False):
    cmd = ['ffmpeg', '-v', 'error', '-nostdin', *map(str, a)]
    return subprocess.check_output(cmd) if saida else subprocess.check_call(cmd)


def tamanho(f):
    r = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                 'stream=width,height', '-of', 'csv=p=0', str(f)]).decode().strip().strip(',')
    w, h = r.split(',')[:2]
    return int(w), int(h)


def quadro(f, t):
    png = ff('-ss', t, '-i', f, '-frames:v', 1, '-f', 'image2pipe', '-vcodec', 'png', '-', saida=True)
    return Image.open(io.BytesIO(png))


def cortes_de_plano(a):
    """a: quadros em cinza (n, h, w). Devolve os índices onde começa um plano novo."""
    if len(a) < 2:
        return []
    d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
    cortes = []
    for i, v in enumerate(d):
        viz = np.concatenate([d[max(0, i - 3):i], d[i + 1:i + 4]])
        base = float(np.median(viz)) if len(viz) else 0.0
        if v > max(14.0, 2.2 * base + 3):   # pico contra os vizinhos: chicote de câmera não conta como corte
            cortes.append(i + 1)
    return cortes


def tarjas(f, ts, w, h, lim_l=14, lim_c=10, minimo=.5, margem=(0, 0)):
    """Caixa útil sem tarjas pretas. Mede em vários quadros (ts) e fica com a união, e trata a tarja
    como simétrica (letterbox e pillarbox são): um cartão de texto em fundo preto não vira recorte."""
    ts = ts if isinstance(ts, (list, tuple)) else [ts]
    y0, y1, x0, x1 = h, 0, w, 0
    for t in ts:
        im = np.asarray(quadro(f, t).convert('L'), dtype=np.float32)
        rows = np.where(im.mean(axis=1) > lim_l)[0]
        cols = np.where(im.mean(axis=0) > lim_c)[0]
        if len(rows):
            y0, y1 = min(y0, int(rows[0])), max(y1, int(rows[-1]) + 1)
        if len(cols):
            x0, x1 = min(x0, int(cols[0])), max(x1, int(cols[-1]) + 1)
    ty, tx = (min(y0, h - y1) if y1 > y0 else 0), (min(x0, w - x1) if x1 > x0 else 0)
    y0, y1 = ty + margem[0], h - ty - margem[1]
    x0, x1 = tx + margem[0], w - tx - margem[1]
    if ty == 0:
        y0, y1 = 0, h
    if tx == 0:
        x0, x1 = 0, w
    if y1 - y0 < h * minimo:
        y0, y1 = 0, h
    if x1 - x0 < w * minimo:
        x0, x1 = 0, w
    return x0, y0, x1, y1


def amostras(f, ini, dur, n=9, folga=12):
    """Pontos para medir as tarjas: a tarja é do formato da fonte, não do plano, então mede numa
    janela larga em volta do corte (um plano escuro ou um cartão de texto sozinho engana)."""
    total = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                           '-of', 'csv=p=0', str(f)]).decode().strip() or ini + dur)
    a, b = max(0.0, ini - folga), min(total - .05, ini + dur + folga)
    return [round(a + (b - a) * (k + .5) / n, 3) for k in range(n)] + [round(ini + dur / 2, 3)]


def aplica_recorte(caixa, rec):
    if not rec:
        return caixa
    x0, y0, x1, y1 = caixa
    ex, ey, ew, eh = rec
    W, H = x1 - x0, y1 - y0
    return x0 + int(W * ex), y0 + int(H * ey), x0 + int(W * (ex + ew)), y0 + int(H * (ey + eh))


def para_16x9(caixa):
    x0, y0, x1, y1 = caixa
    cw, ch = x1 - x0, y1 - y0
    if cw / ch > 16 / 9:
        nw = int(ch * 16 / 9)
        x0 += (cw - nw) // 2
        cw = nw
    else:
        nh = int(cw * 9 / 16)
        y0 += (ch - nh) // 2
        ch = nh
    return cw - cw % 2, ch - ch % 2, x0, y0


def limpa(p):
    shutil.rmtree(p, ignore_errors=True)
    p.mkdir(parents=True)


def corte_padrao(c, f, pasta):
    t, md = c['t'], c['dur']
    w, h = tamanho(f)
    s0 = max(0.0, t - 4)
    raw = ff('-ss', s0, '-t', 10, '-i', f, '-vf', f'fps={FPS},scale=96:54', '-pix_fmt', 'gray', '-f', 'rawvideo', '-', saida=True)
    a = np.frombuffer(raw, np.uint8).reshape(-1, 54, 96).astype(np.float32)
    cuts = cortes_de_plano(a)
    it = min(int(round((t - s0) * FPS)), len(a) - 1)
    ia = max([k for k in cuts if k <= it] + [0]) + 1
    ib = min([k for k in cuts if k > it] + [len(a)]) - 1
    n = int(md * FPS)
    if ib - ia > n:
        st = min(max(ia, it - n // 3), ib - n)
        ia, ib = st, st + n
    ini = s0 + ia / FPS
    dur = max(.3, (ib - ia) / FPS)
    caixa = aplica_recorte(tarjas(f, amostras(f, ini, dur), w, h), c.get('recorte'))
    cw, ch, x0, y0 = para_16x9(caixa)
    ow, oh = (1920, 1080) if ch >= 800 else (1280, 720)
    limpa(pasta)
    vf = f'fps={FPS},crop={cw}:{ch}:{x0}:{y0},scale={ow}:{oh}:flags=lanczos' + (',reverse' if c.get('inverte') else '')
    ff('-ss', round(ini, 3), '-t', round(dur, 3), '-i', f, '-vf', vf, '-q:v', 3, pasta / '%03d.jpg')
    return ini, ch


def corte_real(c, f, pasta):
    ini, rev = c['t'], c.get('inverte')
    dur = c['dur'] if c.get('fixa') else round(c['dur'] + .35, 2)
    w, h = tamanho(f)
    caixa = tarjas(f, amostras(f, ini, dur), w, h, 14, 14, .4, (2, 1))
    ch = caixa[3] - caixa[1]
    x0, y0, x1, y1 = aplica_recorte(caixa, c.get('recorte'))
    ow, oh = (1920, 1080) if ch >= 700 else (1280, 720)
    limpa(pasta)
    vf = (f'fps={FPS},crop={x1 - x0}:{y1 - y0}:{x0}:{y0},scale={ow}:{oh}:force_original_aspect_ratio=increase,'
          f'crop={ow}:{oh}' + (',reverse' if rev else ''))
    ff('-ss', ini, '-t', dur, '-i', f, '-vf', vf, '-q:v', 3, pasta / '%03d.jpg')
    if c.get('maior'):
        fs = sorted(pasta.glob('*.jpg'))
        if len(fs) > 4:
            a = np.stack([np.asarray(Image.open(x).convert('L').resize((96, 54)), dtype=np.float32) for x in fs])
            cuts = [0] + cortes_de_plano(a) + [len(fs)]
            k = max(range(len(cuts) - 1), key=lambda i: cuts[i + 1] - cuts[i])
            fica = fs[cuts[k]:cuts[k + 1]]
            ini += cuts[k] / FPS if not rev else (len(fs) - cuts[k + 1]) / FPS
            for x in fs:
                if x not in fica:
                    x.unlink()
            for i, x in enumerate(fica):
                x.rename(pasta / f't{i + 1:03d}.jpg')
            for i in range(len(fica)):
                (pasta / f't{i + 1:03d}.jpg').rename(pasta / f'{i + 1:03d}.jpg')
    return ini, ch


def still(c, f, pasta_stills):
    w, h = tamanho(f)
    x0, y0, x1, y1 = aplica_recorte(tarjas(f, amostras(f, c['t'], 0), w, h), c.get('recorte'))
    im = quadro(f, c['t']).convert('RGB').crop((x0, y0, x1, y1))
    pasta_stills.mkdir(parents=True, exist_ok=True)
    im.save(pasta_stills / (c['nome'] + '.jpg'), quality=92)
    return im.size


def fps_folha(dur):
    return 4 if dur <= 2.5 else 3 if dur <= 6 else 2


def escuros(fs, tempo):
    lum = [float(np.asarray(Image.open(x).convert('L').resize((96, 54))).mean()) for x in fs]
    ivs, ini = [], None
    for i, v in enumerate(lum + [255]):
        if v < 20 and ini is None:
            ini = i
        elif v >= 20 and ini is not None:
            a, b = sorted((tempo(ini), tempo(i - 1)))
            ivs.append([round(a, 2), round(b + 1 / FPS, 2)])
            ini = None
    return ivs


def ocr(fs):
    if not shutil.which('tesseract') or not fs:
        return None
    textos = []
    for x in {fs[0], fs[len(fs) // 2], fs[-1]}:
        r = subprocess.run(['tesseract', str(x), '-', '--psm', '11'], capture_output=True, text=True)
        textos += [l.strip() for l in r.stdout.splitlines() if len(l.strip()) > 2]
    return sorted(set(textos))


def folha(nome, reg, pasta, pasta_folhas, inverte=False, com_ocr=False):
    fs = sorted(pasta.glob('*.jpg'))
    if not fs:
        return None
    arq, ini, dur = reg[0], reg[1], reg[2]
    n = len(fs)
    tempo = (lambda i: ini + (n - 1 - i) / FPS) if inverte else (lambda i: ini + i / FPS)
    passo = max(1, round(FPS / fps_folha(dur)))
    escolhidos = list(range(0, n, passo))
    tw = 256
    th = round(tw * Image.open(fs[0]).height / Image.open(fs[0]).width)
    cols = 6
    linhas = (len(escolhidos) + cols - 1) // cols
    topo = 22
    W, H = cols * tw, topo + linhas * (th + 14)
    img = Image.new('RGB', (W, H), (12, 12, 12))
    d = ImageDraw.Draw(img)
    fonte = ImageFont.load_default()
    d.text((4, 4), f'{nome}  ·  {arq}  ·  {ini:.2f} s + {dur:.2f} s  ·  {n} quadros', fill=(230, 230, 230), font=fonte)
    for k, i in enumerate(escolhidos):
        x, y = (k % cols) * tw, topo + (k // cols) * (th + 14)
        img.paste(Image.open(fs[i]).convert('RGB').resize((tw, th)), (x, y + 14))
        d.text((x + 3, y + 1), f'{tempo(i):.2f}', fill=(255, 210, 0), font=fonte)
    pasta_folhas.mkdir(parents=True, exist_ok=True)
    img.save(pasta_folhas / (nome + '.jpg'), quality=88)
    info = dict(arquivo=arq, inicio=ini, duracao=dur, qps_folha=fps_folha(dur), escuro=escuros(fs, tempo))
    if com_ocr:
        info['texto_ocr'] = ocr(fs)
    return info


def le_lista(arq):
    t = pathlib.Path(arq).read_text(encoding='utf-8')
    if arq.endswith('.json'):
        return json.loads(t)
    itens = []
    for n, l in enumerate(t.splitlines(), 1):
        l = l.split('#', 1)[0].split()
        if not l:
            continue
        if len(l) < 3:
            sys.exit(f'{arq}:{n}: precisa de nome, arquivo e t')
        c = dict(nome=l[0], arquivo=l[1], t=float(l[2]))
        resto = l[3:]
        if resto and resto[0].replace('.', '', 1).isdigit():
            c['dur'] = float(resto.pop(0))
        for o in resto:
            if o.startswith('recorte='):
                c['recorte'] = [float(v) for v in o[8:].split(',')]
            elif o in ('real', 'maior', 'inverte', 'fixa', 'still'):
                c[o] = True
            else:
                sys.exit(f'{arq}:{n}: opção desconhecida {o!r}')
        itens.append(c)
    return itens


def acha_fonte(arquivo, fontes):
    for p in (pathlib.Path(arquivo), fontes / arquivo, fontes / (arquivo + '.mp4')):
        if p.is_file():
            return p
    raise FileNotFoundError(f'não achei {arquivo} (procurei também em {fontes})')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('lista', nargs='?')
    ap.add_argument('--um', nargs='+', metavar='NOME ARQUIVO T [DUR]', help='um corte sem lista')
    ap.add_argument('--fontes', default='fontes/oficiais')
    ap.add_argument('--saida', default='video/c')
    ap.add_argument('--stills', default='fontes/stills')
    ap.add_argument('--folhas', default='fontes/folhas')
    ap.add_argument('--so', nargs='*')
    ap.add_argument('--refaz', action='store_true')
    ap.add_argument('--real', action='store_true')
    ap.add_argument('--manter-maior', action='store_true')
    ap.add_argument('--fixa', action='store_true')
    ap.add_argument('--inverter', action='store_true')
    ap.add_argument('--still', action='store_true')
    ap.add_argument('--recorte', help='x,y,largura,altura em frações')
    ap.add_argument('--folha', action='store_true')
    ap.add_argument('--ocr', action='store_true')
    a = ap.parse_args()
    if a.um:
        if len(a.um) < 3:
            ap.error('--um NOME ARQUIVO T [DUR]')
        itens = [dict(nome=a.um[0], arquivo=a.um[1], t=float(a.um[2]), **({'dur': float(a.um[3])} if len(a.um) > 3 else {}))]
    elif a.lista:
        itens = le_lista(a.lista)
    else:
        ap.error('passe a lista ou --um')
    for c in itens:
        c.setdefault('dur', 3.0)
        for chave, flag in (('real', a.real), ('maior', a.manter_maior), ('fixa', a.fixa), ('inverte', a.inverter), ('still', a.still)):
            c[chave] = c.get(chave) or flag
        if a.recorte and 'recorte' not in c:
            c['recorte'] = [float(v) for v in a.recorte.split(',')]
    fontes, saida = pathlib.Path(a.fontes), pathlib.Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)
    jp = saida / '_cortes.json'
    J = json.loads(jp.read_text()) if jp.exists() else {}
    fp = pathlib.Path(a.folhas) / '_folhas.json'
    FJ = json.loads(fp.read_text()) if fp.exists() else {}
    sp = pathlib.Path(a.stills) / '_stills.json'
    SJ = json.loads(sp.read_text()) if sp.exists() else {}
    erros = 0
    for c in itens:
        nome = c['nome']
        if a.so and nome not in a.so:
            continue
        try:
            f = acha_fonte(c['arquivo'], fontes)
            if c['still']:
                lw, lh = still(c, f, pathlib.Path(a.stills))
                SJ[nome] = [c['arquivo'], c['t'], lw, lh]
                sp.write_text(json.dumps(SJ, ensure_ascii=False, indent=0))
                print('still', nome, c['arquivo'], c['t'], f'{lw}x{lh}', flush=True)
                continue
            pasta = saida / nome
            if a.refaz or nome not in J or not pasta.is_dir():
                ini, ch = (corte_real if c['real'] else corte_padrao)(c, f, pasta)
                k = len(list(pasta.glob('*.jpg')))
                J[nome] = [c['arquivo'], round(ini, 2), round(k / FPS, 2), k, int(ch)]
                jp.write_text(json.dumps(J, ensure_ascii=False, indent=0))
                aviso = '  ABAIXO DE 720p' if ch < 720 else ''
                print(nome, *J[nome], ('real' if c['real'] else ''), aviso, flush=True)
            if a.folha:
                info = folha(nome, J[nome], pasta, pathlib.Path(a.folhas), c['inverte'], a.ocr)
                FJ[nome] = info
                fp.write_text(json.dumps(FJ, ensure_ascii=False, indent=1))
                print('  folha', pathlib.Path(a.folhas) / (nome + '.jpg'), '| escuro:', info['escuro'] or 'nenhum', flush=True)
        except Exception as e:
            erros += 1
            print('ERRO', nome, str(e)[:240], flush=True)
    sys.exit(1 if erros else 0)


if __name__ == '__main__':
    main()
