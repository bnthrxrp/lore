#!/usr/bin/env python3
"""voz_tempos.py · tempos de cada palavra da narração, para prender as cenas à voz.

Uso:
  python3 voz_tempos.py voz.wav                        grava voz.json ao lado
  python3 voz_tempos.py voz.wav --texto voz.txt        usa o texto da voz para dividir as frases
  python3 voz_tempos.py voz.wav --lingua pt --modelo large-v3
  python3 voz_tempos.py voz.wav --deixas cenas.js      confere se toda deixa T(n, 'palavra') existe

Motor: mlx-whisper no Apple Silicon, faster-whisper nos outros (CPU ou CUDA); se um falhar, tenta o outro.
--motor mlx|faster força um deles.
Saída (voz.json):
  {"arquivo": "voz.wav", "duracao": 1464.2,
   "frases": [{"i": 0, "ini": 0.0, "fim": 3.1, "texto": "...",
               "palavras": [{"p": "Desde", "ini": 0.0, "fim": 0.4}, ...]}, ...]}
Com --texto, cada linha não vazia do arquivo é uma frase, na ordem da fala, e o índice dela é o
que o motor usa em C(frase, ...). As palavras do Whisper são alinhadas ao texto (difflib), então erro de transcrição não desloca as frases seguintes.
Sem --texto, as frases são cortadas no ponto final, de exclamação ou de interrogação.
"""
import argparse, difflib, json, pathlib, platform, re, sys, unicodedata


def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^\w]', '', ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn'))


def _faster(audio, lingua, modelo):
    from faster_whisper import WhisperModel
    m = WhisperModel(modelo, device='auto', compute_type='auto')
    segs, info = m.transcribe(audio, language=lingua, word_timestamps=True, vad_filter=False)
    pal = [dict(p=w.word.strip(), ini=round(w.start, 3), fim=round(w.end, 3)) for s in segs for w in (s.words or [])]
    return pal, info.duration


def _mlx(audio, lingua, modelo):
    import mlx_whisper
    repo = modelo if '/' in modelo else f'mlx-community/whisper-{modelo}-mlx'
    r = mlx_whisper.transcribe(audio, path_or_hf_repo=repo, language=lingua, word_timestamps=True)
    pal = [dict(p=w['word'].strip(), ini=round(w['start'], 3), fim=round(w['end'], 3))
           for s in r['segments'] for w in s.get('words', [])]
    return pal, (pal[-1]['fim'] if pal else 0.0)


def transcreve(audio, lingua, modelo, motor='auto'):
    """auto: no Apple Silicon tenta mlx-whisper primeiro; nos outros, faster-whisper. Se um falhar, tenta o outro."""
    if motor == 'auto':
        mac_arm = sys.platform == 'darwin' and platform.machine() == 'arm64'
        ordem = ['mlx', 'faster'] if mac_arm else ['faster', 'mlx']
    else:
        ordem = [motor]
    erros = []
    for m in ordem:
        try:
            return (_mlx if m == 'mlx' else _faster)(audio, lingua, modelo)
        except Exception as e:
            erros.append(f'{m}: {type(e).__name__}: {str(e)[:160]}')
            print(f'aviso: {erros[-1]}', file=sys.stderr)
    sys.exit('nenhum motor de transcrição funcionou. Instale faster-whisper (pip install faster-whisper) '
             'ou, no Apple Silicon, mlx-whisper (pip install mlx-whisper).\n  ' + '\n  '.join(erros))


def frases_pelo_ponto(pal):
    frases, atual = [], []
    for w in pal:
        atual.append(w)
        if re.search(r'[.!?]["”»)]?$', w['p']):
            frases.append(atual)
            atual = []
    if atual:
        frases.append(atual)
    return frases


def frases_pelo_texto(pal, linhas):
    """Alinha as palavras do Whisper ao texto (difflib) e corta onde começa cada linha.
    Aguenta palavra trocada, faltando ou sobrando; linha sem nenhum casamento cai na proporção."""
    tok, dono, prim = [], [], {}
    for i, l in enumerate(linhas):
        for x in l.split():
            n = norm(x)
            if n:
                prim.setdefault(i, len(tok))
                tok.append(n)
                dono.append(i)
    wn = [norm(w['p']) for w in pal]
    mapa = {}
    for a, b, n in difflib.SequenceMatcher(None, tok, wn, autojunk=False).get_matching_blocks():
        for k in range(n):
            mapa[a + k] = b + k
    L, ini = len(linhas), []
    for i in range(L):
        t0 = prim.get(i, len(tok))
        casados = [t for t in range(t0, len(tok)) if dono[t] == i and t in mapa]
        if casados:
            ini.append(mapa[casados[0]] - (casados[0] - t0))
        else:
            ini.append(round(t0 * len(wn) / max(1, len(tok))))
    ini[0] = 0
    for i in range(1, L):
        ini[i] = max(ini[i - 1], min(max(ini[i], 0), len(pal)))
    return [pal[ini[i]:(ini[i + 1] if i + 1 < L else len(pal))] for i in range(L)]


def confere_deixas(arq, frases):
    src = pathlib.Path(arq).read_text(encoding='utf-8')
    falta = 0
    for n, palavra in re.findall(r"T\(\s*(\d+)\s*,\s*['\"]([^'\"]+)['\"]", src):
        n = int(n)
        if n >= len(frases) or not any(norm(w['p']).startswith(norm(palavra)) for w in frases[n]['palavras']):
            falta += 1
            perto = ' '.join(w['p'] for w in frases[n]['palavras']) if n < len(frases) else '(frase não existe)'
            print(f'DEIXA SEM ÂNCORA  T({n}, {palavra!r})  frase {n}: {perto[:120]}')
    print(f'{falta} deixas sem âncora' if falta else 'todas as deixas existem na voz')
    return falta


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('audio')
    ap.add_argument('--texto', help='texto da voz, uma frase por linha')
    ap.add_argument('--saida')
    ap.add_argument('--lingua', default='pt')
    ap.add_argument('--modelo', default='large-v3')
    ap.add_argument('--motor', choices=['auto', 'mlx', 'faster'], default='auto')
    ap.add_argument('--deixas', help='arquivo de cenas para conferir as deixas T(n, palavra)')
    ap.add_argument('--usa', help='voz.json já gerado (pula a transcrição; útil com --deixas)')
    a = ap.parse_args()
    saida = pathlib.Path(a.saida or pathlib.Path(a.audio).with_suffix('.json'))
    if a.usa:
        doc = json.loads(pathlib.Path(a.usa).read_text())
    else:
        pal, dur = transcreve(a.audio, a.lingua, a.modelo, a.motor)
        if a.texto:
            linhas = [l.strip() for l in pathlib.Path(a.texto).read_text(encoding='utf-8').splitlines() if l.strip()]
            grupos = frases_pelo_texto(pal, linhas)
            textos = linhas
        else:
            grupos = frases_pelo_ponto(pal)
            textos = [' '.join(w['p'] for w in g) for g in grupos]
        frases = [dict(i=i, ini=g[0]['ini'] if g else None, fim=g[-1]['fim'] if g else None, texto=t, palavras=g)
                  for i, (g, t) in enumerate(zip(grupos, textos))]
        doc = dict(arquivo=pathlib.Path(a.audio).name, duracao=round(dur, 2), frases=frases)
        saida.write_text(json.dumps(doc, ensure_ascii=False, indent=1))
        vazias = [f['i'] for f in frases if not f['palavras']]
        print(f'{saida}: {len(frases)} frases, {len(pal)} palavras, {dur:.1f} s'
              + (f'  | frases sem palavra: {vazias}' if vazias else ''))
    if a.deixas:
        sys.exit(1 if confere_deixas(a.deixas, doc['frases']) else 0)


if __name__ == '__main__':
    main()
