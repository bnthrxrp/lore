#!/usr/bin/env python3
"""commons.py · busca e baixa fotos livres do Wikimedia Commons, com licença, autor, sha1 e crédito.

Uso:
  python3 commons.py alvos.json --dir fontes/commons
  python3 commons.py alvos.csv  --dir fontes/commons
  python3 commons.py --dir fontes/commons --troca chave "File:Nome exato.jpg"

alvos.json: {"chave": "consulta", ...}      alvos.csv: chave,consulta (sem cabeçalho)

Só aceita CC BY, CC BY-SA, CC0 e domínio público; lado menor >= 700 px; JPEG ou PNG.
Acima de 1920 px de largura baixa a miniatura de 1920. Pula o que já existe.
O índice fica em <dir>/indice.json. Defina DOSSIER_CONTATO (URL ou e-mail do projeto)
para o User-Agent; o Commons recusa (429) cliente genérico.
"""
import argparse, csv, datetime, hashlib, html, json, os, pathlib, re, sys, time, urllib.parse, urllib.request

API = 'https://commons.wikimedia.org/w/api.php'
LIVRE = re.compile(r'^(cc[ -]by|cc0|public domain|pd|no restrictions|cc-zero)', re.I)
CONTATO = os.environ.get('DOSSIER_CONTATO', 'https://github.com/bnthrxrp/lore')
UA = f'dossier-acervo/1.0 ({CONTATO}; one-off fetch of Commons files for a video archive) python-urllib'
PAUSA = 2.5


def req(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60)


def api(**p):
    p.update(action='query', format='json', formatversion='1')
    for tentativa in range(4):
        try:
            with req(API + '?' + urllib.parse.urlencode(p)) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429 or tentativa == 3:
                raise
            time.sleep(15 * (tentativa + 1))


def tira(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s or '')).strip()


def ficha(p):
    ii = p['imageinfo'][0]
    m = ii.get('extmetadata', {})
    g = lambda k: tira(m.get(k, {}).get('value'))
    return dict(titulo=p['title'], largura=ii['width'], altura=ii['height'], mime=ii['mime'],
                licenca=g('LicenseShortName'), url_licenca=g('LicenseUrl'), autor=g('Artist')[:160],
                data=g('DateTimeOriginal')[:40], descricao=g('ImageDescription')[:200], sha1=ii['sha1'],
                baixa=ii.get('thumburl') if ii['width'] > 1920 else ii['url'])


PROPS = dict(prop='imageinfo', iiprop='url|size|sha1|mime|extmetadata', iiurlwidth=1920)


def candidatos(q, n=12):
    d = api(generator='search', gsrsearch=q + ' filetype:bitmap', gsrnamespace=6, gsrlimit=n, **PROPS)
    pags = sorted(d.get('query', {}).get('pages', {}).values(), key=lambda p: p.get('index', 0))
    return [ficha(p) for p in pags if 'imageinfo' in p]


def exato(titulo):
    p = list(api(titles=titulo, **PROPS)['query']['pages'].values())[0]
    if 'imageinfo' not in p:
        raise SystemExit(f'não achei {titulo}')
    return ficha(p)


def bom(c):
    return LIVRE.match(c['licenca'] or '') and min(c['largura'], c['altura']) >= 700 and c['mime'] in ('image/jpeg', 'image/png')


def baixa(pasta, chave, c, ind, outros=()):
    for f in pasta.glob(chave + '.*'):
        f.unlink()
    ext = '.png' if c['mime'] == 'image/png' else '.jpg'
    time.sleep(PAUSA)
    with req(c['baixa']) as r:
        dados = r.read()
    if '/thumb/' not in c['baixa'] and hashlib.sha1(dados).hexdigest() != c['sha1']:
        raise RuntimeError('sha1 não confere')
    (pasta / (chave + ext)).write_bytes(dados)
    ind[chave] = dict(arquivo=chave + ext, titulo_commons=c['titulo'][5:],
                      pagina='https://commons.wikimedia.org/wiki/' + urllib.parse.quote(c['titulo'].replace(' ', '_')),
                      **{k: c[k] for k in ('largura', 'altura', 'licenca', 'url_licenca', 'autor', 'data', 'descricao', 'sha1')},
                      baixado_em=str(datetime.date.today()), outros=[o['titulo'] for o in outros],
                      credito_na_tela=f"Foto: {c['autor'] or 'autor desconhecido'}, {c['licenca']}")
    (pasta / 'indice.json').write_text(json.dumps(ind, ensure_ascii=False, indent=1))
    print('ok', chave, '|', c['titulo'], '|', c['licenca'], '|', c['largura'], 'x', c['altura'], flush=True)


def le_alvos(arq):
    t = pathlib.Path(arq).read_text(encoding='utf-8')
    if arq.endswith('.json'):
        return json.loads(t)
    return {l[0].strip(): l[1].strip() for l in csv.reader(t.splitlines()) if len(l) >= 2 and not l[0].startswith('#')}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('alvos', nargs='?')
    ap.add_argument('--dir', default='fontes/commons')
    ap.add_argument('--troca', nargs=2, metavar=('CHAVE', 'TITULO'))
    ap.add_argument('--so', nargs='*', help='só estas chaves')
    a = ap.parse_args()
    pasta = pathlib.Path(a.dir)
    pasta.mkdir(parents=True, exist_ok=True)
    ind = json.loads((pasta / 'indice.json').read_text()) if (pasta / 'indice.json').exists() else {}
    if a.troca:
        baixa(pasta, a.troca[0], exato(a.troca[1]), ind)
        return
    if not a.alvos:
        ap.error('passe o arquivo de alvos ou --troca')
    falta = 0
    for chave, q in le_alvos(a.alvos).items():
        if a.so and chave not in a.so:
            continue
        if chave in ind and (pasta / ind[chave]['arquivo']).exists():
            continue
        try:
            cs = candidatos(q)
            bons = [c for c in cs if bom(c)]
            if not bons:
                falta += 1
                print('NADA', chave, '|', [(c['titulo'], c['licenca'], c['largura']) for c in cs][:4], flush=True)
            else:
                baixa(pasta, chave, bons[0], ind, bons[1:])
        except Exception as e:
            falta += 1
            print('ERRO', chave, repr(e)[:200], flush=True)
            time.sleep(8)
        time.sleep(PAUSA)
    sys.exit(1 if falta else 0)


if __name__ == '__main__':
    main()
