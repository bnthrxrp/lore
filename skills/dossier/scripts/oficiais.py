#!/usr/bin/env python3
"""oficiais.py · baixa trailers, teasers e cenas de canal oficial com yt-dlp e registra cada um.

Uso:
  python3 oficiais.py lista.txt --canais canais.txt --dir fontes/oficiais
  python3 oficiais.py lista.txt --canais UCxxxx=Estudio UCyyyy=Franquia
  python3 oficiais.py lista.txt --canais canais.txt --so trailer1 teaser2
  python3 oficiais.py lista.txt --canais canais.txt --confere     (só lê os metadados, não baixa)

lista.txt, uma linha por vídeo (# comenta):
  <id_ou_url> <nome> | <crédito na tela>
  dQw4w9WgXcQ trailer-1965 | Cena: Título © Estúdio, 1965

canais.txt, um por linha: <channel_id>[=nome]. O canal é conferido pelo channel_id do
.info.json, não pelo nome. Se o canal não estiver na lista, o arquivo é apagado e a
linha sai como RECUSADO. --aceita-qualquer desliga a trava (fica registrado no índice).

Precisa de yt-dlp e Node (o YouTube pede o desafio de JavaScript: --js-runtimes node).
O índice fica em <dir>/indice.json.
"""
import argparse, datetime, hashlib, json, pathlib, re, shutil, subprocess, sys

FORMATO = 'bv*[height<=1080][vcodec^=avc1]+ba[ext=m4a]/bv*[height<=1080]+ba/b[height<=1080]'
LICENCA = 'Material protegido. Trecho curto como citação e comentário, com crédito na tela.'


def url_de(x):
    if re.fullmatch(r'[\w-]{11}', x):
        return 'https://www.youtube.com/watch?v=' + x
    return x


def le_lista(arq):
    itens = []
    for n, l in enumerate(pathlib.Path(arq).read_text(encoding='utf-8').splitlines(), 1):
        l = l.strip()
        if not l or l.startswith('#'):
            continue
        frente, _, credito = l.partition('|')
        partes = frente.split()
        if len(partes) < 2:
            sys.exit(f'{arq}:{n}: falta o nome ({l!r})')
        itens.append(dict(url=url_de(partes[0]), nome=partes[1], credito=credito.strip()))
    return itens


def le_canais(vals):
    canais = {}
    for v in vals or []:
        p = pathlib.Path(v)
        linhas = p.read_text(encoding='utf-8').splitlines() if p.exists() else [v]
        for l in linhas:
            l = l.split('#', 1)[0].strip()
            if l:
                cid, _, nome = l.partition('=')
                canais[cid.strip()] = nome.strip()
    return canais


def ytdlp(args):
    return subprocess.run(['yt-dlp', '--js-runtimes', 'node', '--no-playlist', *args],
                          capture_output=True, text=True)


def metadados(url):
    r = ytdlp(['--dump-json', '--skip-download', url])
    if r.returncode:
        raise RuntimeError(r.stderr.strip().splitlines()[-1] if r.stderr.strip() else 'yt-dlp falhou')
    return json.loads(r.stdout.splitlines()[-1])


def sha1(p):
    h = hashlib.sha1()
    with open(p, 'rb') as f:
        for bloco in iter(lambda: f.read(1 << 20), b''):
            h.update(bloco)
    return h.hexdigest()


def registro(info, it, canais, arq=None):
    cid = info.get('channel_id', '')
    reg = dict(origem='YouTube, yt-dlp --js-runtimes node', pagina=info.get('webpage_url') or it['url'],
               canal=info.get('channel') or info.get('uploader', ''), canal_id=cid,
               canal_verificado=cid in canais, titulo=info.get('title', ''), data_envio=info.get('upload_date', ''),
               largura=info.get('width'), altura=info.get('height'), duracao_s=info.get('duration'),
               licenca=LICENCA, autor=canais.get(cid) or info.get('channel', ''),
               baixado_em=str(datetime.date.today()), credito_na_tela=it['credito'], cortes_conferidos=[])
    if arq:
        reg.update(arquivo=arq.name, info_json=arq.with_suffix('.info.json').name, sha1=sha1(arq),
                   legendas=sorted(s.name for s in arq.parent.glob(arq.stem + '.*.srt')))
    return reg


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('lista')
    ap.add_argument('--canais', nargs='*', help='arquivo ou channel_id[=nome]')
    ap.add_argument('--dir', default='fontes/oficiais')
    ap.add_argument('--so', nargs='*', help='só estes nomes')
    ap.add_argument('--confere', action='store_true', help='só confere canal e resolução, sem baixar')
    ap.add_argument('--aceita-qualquer', action='store_true', help='não recusa canal fora da lista')
    ap.add_argument('--legendas', default='pt,pt-BR,en')
    a = ap.parse_args()
    if not shutil.which('yt-dlp'):
        sys.exit('instale o yt-dlp (pip install -U yt-dlp)')
    canais = le_canais(a.canais)
    if not canais and not a.aceita_qualquer:
        ap.error('passe --canais com os channel_id oficiais, ou --aceita-qualquer')
    pasta = pathlib.Path(a.dir)
    pasta.mkdir(parents=True, exist_ok=True)
    ind_p = pasta / 'indice.json'
    ind = json.loads(ind_p.read_text()) if ind_p.exists() else {}
    falha = 0
    for it in le_lista(a.lista):
        nome = it['nome']
        if a.so and nome not in a.so:
            continue
        mp4 = pasta / (nome + '.mp4')
        if mp4.exists() and nome in ind and not a.confere:
            continue
        try:
            info = metadados(it['url'])
            cid = info.get('channel_id', '')
            ok = cid in canais or a.aceita_qualquer
            resumo = f"{nome} | {info.get('channel')} ({cid}) | {info.get('height')}p | {info.get('duration')} s"
            if not ok:
                falha += 1
                print('RECUSADO', resumo, '| canal fora da lista', flush=True)
                continue
            if a.confere:
                print('ok', resumo, flush=True)
                continue
            r = ytdlp(['-f', FORMATO, '--merge-output-format', 'mp4', '--write-info-json',
                       '--write-subs', '--sub-langs', a.legendas, '--convert-subs', 'srt',
                       '-o', str(pasta / (nome + '.%(ext)s')), it['url']])
            if r.returncode or not mp4.exists():
                raise RuntimeError((r.stderr.strip().splitlines() or ['sem saída'])[-1])
            info = json.loads(mp4.with_suffix('.info.json').read_text())
            if info.get('channel_id') != cid:
                mp4.unlink()
                raise RuntimeError('channel_id mudou entre a conferência e o download')
            ind[nome] = registro(info, it, canais, mp4)
            ind_p.write_text(json.dumps(ind, ensure_ascii=False, indent=1))
            print('ok', resumo, flush=True)
        except Exception as e:
            falha += 1
            print('ERRO', nome, str(e)[:240], flush=True)
    sys.exit(1 if falha else 0)


if __name__ == '__main__':
    main()
