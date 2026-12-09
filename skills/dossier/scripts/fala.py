#!/usr/bin/env python3
"""fala.py · mede o texto da narração antes da voz, para o portão de história.

Uso:
  python3 fala.py roteiro.md                          medidas gerais
  python3 fala.py roteiro.md --chave "controle|auge"  onde a chave de leitura aparece (regex, sem diferenciar maiúsculas)
  python3 fala.py roteiro.md --acha "guia de aves"    posição de qualquer trecho (texto literal; repita a opção)
  python3 fala.py roteiro.md --ppm 150                palavras por minuto da voz (padrão 155)
  python3 fala.py roteiro.md --veiculos "Omelete,Empire"   veículos a contar além da lista padrão
  python3 fala.py roteiro.md --so-fala > fala.txt     só a narração, para entregar ao leitor frio

Lê três formatos: blocos "### B01 · título" com a narração depois de "**Fala**";
blocos marcados por uma linha "[B01]"; ou texto corrido (vira um bloco só).

Mostra:
  blocos      palavras, posição em % das palavras e tempo estimado de cada bloco
  marcos      a frase que cai em 1:00 e a que cai em 33%, 50% e 67%
  chave       cada ocorrência da chave, com bloco e posição; quantas caem entre 30% e 70%
  abertura    a primeira frase e o tamanho dela
  pontes      a última frase de cada bloco
  avisos      frases que citam veículo de imprensa por mil palavras, frases que começam por
              "Segundo", trecho repetido mais de duas vezes (fora títulos, nomes e números),
              frase de pesquisa, marca proibida (travessão, meia-risca, reticências)

Não dá veredito. Quem julga é o leitor do portão (references/portao.md).
Grava <nome>_fala.json ao lado do arquivo e sai com 1 se houver marca proibida.
"""
import argparse, collections, json, pathlib, re, sys

VEICULOS = ("Variety|Deadline|Hollywood Reporter|TheWrap|The Wrap|IndieWire|Empire|Collider|IGN|Polygon|Kotaku|"
            "Bloomberg|Reuters|Forbes|New York Times|Los Angeles Times|Wall Street Journal|Guardian|BBC|"
            "Entertainment Weekly|Vanity Fair|Rolling Stone|Omelete|Folha de S|Estadão|Estadao|G1|UOL|revista Veja|O Globo|"
            "Screen Rant|ScreenRant|GamesRadar|Eurogamer|Jovem Nerd|AdoroCinema|Box Office Mojo|The Numbers")
PESQUISA = (r"nas fontes|fontes consultadas|leitura deste arquivo|pelas contas deste|reportad[oa]s? em cerca|"
            r"entram? nesta ficha|segundo a wikip[eé]dia|neste v[ií]deo|neste cap[ií]tulo|este v[ií]deo vai|"
            r"n[aã]o foi poss[ií]vel confirmar|at[eé] o fechamento")
NUMEROS = set("zero um uma dois duas três quatro cinco seis sete oito nove dez onze doze treze catorze quatorze quinze dezesseis "
              "dezessete dezoito dezenove vinte trinta quarenta cinquenta sessenta setenta oitenta noventa cem cento duzentos "
              "trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos mil milhão milhões bilhão bilhões "
              "dólares reais libras euros".split())
VAZIAS = set("a o as os um uma de do da dos das em no na nos nas e que para por com se ao à aos às é foi mais "
             "como mas ou não já seu sua ele ela isso esse essa este esta the of".split())


def blocos(texto):
    """[(id, fala)] nos três formatos aceitos."""
    out = []
    if re.search(r"^#{2,3} B\d+", texto, flags=re.M):
        partes = re.split(r"^(#{2,3} B\d+[^\n]*)$", texto, flags=re.M)
        for i in range(1, len(partes), 2):
            ident = re.match(r"#{2,3} (B\d+)", partes[i]).group(1)
            corpo = partes[i + 1]
            m = re.search(r"\*\*Fala\*\*:?\s*(.*?)(?=\n\*\*[A-ZÁ-Ú][^*\n]*\*\*|\n#{1,3} |\Z)", corpo, re.S)
            fala = m.group(1) if m else re.split(r"\n\*\*[A-ZÁ-Ú][^*\n]*\*\*", corpo)[0]
            out.append((ident, limpa(fala)))
    elif re.search(r"^\[[A-Z]+\d+\]\s*$", texto, flags=re.M):
        partes = re.split(r"^\[([A-Z]+\d+)\]\s*$", texto, flags=re.M)
        for i in range(1, len(partes), 2):
            out.append((partes[i], limpa(partes[i + 1])))
    else:
        out.append(("B01", limpa(texto)))
    return [(i, f) for i, f in out if f]


def limpa(t):
    t = re.sub(r"^\s*>\s?", "", t, flags=re.M)
    t = re.sub(r"^\s*[|#].*$", "", t, flags=re.M)
    t = re.sub(r"[*_`]", "", t)
    return re.sub(r"[ \t]+", " ", re.sub(r"\n{2,}", "\n", t)).strip()


def frases(t):
    return [f.strip() for f in re.split(r"(?<=[.!?…])[\"”’')\]]*\s+", t.replace("\n", " ")) if f.strip()]


def palavras(t):
    return re.findall(r"[\wÀ-ÿ&$£€%]+(?:[.,'’-][\wÀ-ÿ]+)*", t)


def tempo(n, ppm):
    s = int(n / ppm * 60)
    return f"{s // 60}:{s % 60:02d}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivo")
    ap.add_argument("--chave", help="regex da chave de leitura (tese ou régua)")
    ap.add_argument("--acha", action="append", default=[], help="trecho literal a localizar; pode repetir")
    ap.add_argument("--ppm", type=float, default=155)
    ap.add_argument("--veiculos", default="")
    ap.add_argument("--so-fala", action="store_true")
    a = ap.parse_args()

    caminho = pathlib.Path(a.arquivo)
    bs = blocos(caminho.read_text(encoding="utf-8"))
    if not bs:
        print("Nenhuma narração encontrada.")
        return 2
    if a.so_fala:
        for ident, fala in bs:
            print(f"[{ident}]\n{fala}\n")
        return 0

    # cada frase com bloco e posição de início e fim, em palavras
    linhas, n = [], 0
    for ident, fala in bs:
        for f in frases(fala):
            k = len(palavras(f))
            if k:
                linhas.append({"bloco": ident, "frase": f, "ini": n, "fim": n + k})
                n += k
    total = n
    pct = lambda x: 100 * x / total
    em = lambda alvo: next(l for l in linhas if l["fim"] > min(alvo, total - 1))

    print(f"{caminho.name} · {len(bs)} blocos · {total} palavras · cerca de {tempo(total, a.ppm)} a {a.ppm:g} palavras por minuto\n")

    print("BLOCOS")
    tabela, ini = [], 0
    for ident, fala in bs:
        k = len(palavras(fala))
        tabela.append({"bloco": ident, "palavras": k, "de": round(pct(ini), 1), "ate": round(pct(ini + k), 1)})
        print(f"  {ident:<5}{k:>5} palavras  {pct(ini):5.1f}% a {pct(ini + k):5.1f}%  começa em {tempo(ini, a.ppm)}")
        ini += k

    print("\nMARCOS")
    marcos = {}
    for nome, alvo in (("1:00", int(a.ppm)), ("33%", int(total / 3)), ("50%", int(total / 2)), ("67%", int(total * 2 / 3))):
        l = em(alvo)
        marcos[nome] = {"bloco": l["bloco"], "frase": l["frase"]}
        print(f"  {nome:<5}{l['bloco']}: {l['frase']}")
    b1 = tabela[0]["palavras"]
    print(f"  O primeiro bloco tem {b1} palavras, cerca de {tempo(b1, a.ppm)}.")

    chave = []
    if a.chave:
        print(f"\nCHAVE  /{a.chave}/")
        rx = re.compile(a.chave, re.I)
        for l in linhas:
            if rx.search(l["frase"]):
                p = pct(l["ini"])
                chave.append({"bloco": l["bloco"], "pos": round(p, 1), "frase": l["frase"]})
                print(f"  {p:5.1f}%  {l['bloco']}{'  (miolo)' if 30 <= p <= 70 else ''}: {l['frase']}")
        miolo = sum(1 for c in chave if 30 <= c["pos"] <= 70)
        antes = sum(1 for c in chave if c["pos"] * total / 100 < a.ppm)
        print(f"  {len(chave)} frases; {antes} antes de 1:00; {miolo} entre 30% e 70%.")
        print("  A contagem é por palavra. Se a volta traz fato novo ou só repete, quem diz é o leitor.")

    for alvo in a.acha:
        print(f"\nACHA  \"{alvo}\"")
        hits = [l for l in linhas if alvo.lower() in l["frase"].lower()]
        for l in hits:
            print(f"  {pct(l['ini']):5.1f}%  {l['bloco']}: {l['frase']}")
        if not hits:
            print("  não encontrado")

    print("\nABERTURA")
    k0 = len(palavras(linhas[0]["frase"]))
    print(f"  {k0} palavras: {linhas[0]['frase']}")

    print("\nPONTES (última frase de cada bloco)")
    pontes = []
    for ident, _ in bs:
        ult = [l for l in linhas if l["bloco"] == ident][-1]["frase"]
        pontes.append({"bloco": ident, "frase": ult})
        print(f"  {ident}: {ult}")

    print("\nAVISOS")
    veic = VEICULOS + ("|" + "|".join(re.escape(v.strip()) for v in a.veiculos.split(",") if v.strip()) if a.veiculos else "")
    rx_atr = re.compile(rf"\b(?:{veic})\b|\b[Rr]eportagens? (?:apontaram|apontou|indicam)|\b[Aa] imprensa (?:noticiou|publicou)")
    atr = [{"bloco": l["bloco"], "frase": l["frase"]} for l in linhas if rx_atr.search(l["frase"])]
    dep = [{"bloco": l["bloco"], "frase": l["frase"]} for l in linhas
           if re.match(r"(Segundo|De acordo com|Conforme)\s+(?:[oa]s?\s+)?[A-ZÁ-Ú]", l["frase"])]
    taxa = 1000 * len(atr) / total
    print(f"  A2 frases que citam veículo: {len(atr)}, {taxa:.1f} por mil palavras (limite 5; não conta veículo que é personagem)")
    for x in atr[:12]:
        print(f"     {x['bloco']}: {x['frase'][:150]}")
    if len(atr) > 12:
        print(f"     (+{len(atr) - 12} no json)")
    print(f"     frases que começam por \"Segundo\", \"De acordo com\" ou \"Conforme\": {len(dep)}")
    for x in dep[:6]:
        print(f"     {x['bloco']}: {x['frase'][:150]}")

    # A3: trechos de 5 palavras que aparecem mais de duas vezes
    toks, donos, proprio = [], [], []
    for l in linhas:
        for j, w in enumerate(palavras(l["frase"])):
            toks.append(w.lower()); donos.append(l["bloco"])
            proprio.append(j > 0 and w[:1].isupper() or w[:1].isdigit())
    cont, onde = collections.Counter(), collections.defaultdict(list)
    for i in range(len(toks) - 4):
        g = tuple(toks[i:i + 5])
        if sum(proprio[i:i + 5]) >= 2 or sum(1 for w in g if w in NUMEROS) >= 2:
            continue  # título de obra, nome de pessoa ou número por extenso não é alegação
        if sum(1 for w in g if w not in VAZIAS and w not in NUMEROS) >= 3:
            cont[g] += 1; onde[g].append(donos[i])
    rep, vistos = [], []
    for g, c in cont.most_common():
        if c <= 2:
            break
        if any(len(set(g) & set(v)) >= 4 for v in vistos):
            continue
        vistos.append(g)
        rep.append({"trecho": " ".join(g), "vezes": c, "blocos": sorted(set(onde[g]))})
    print(f"  A3 trecho repetido mais de duas vezes: {len(rep)}")
    for r in rep[:8]:
        print(f"     {r['vezes']}x \"{r['trecho']}\"  ({', '.join(r['blocos'])})")

    rx_p = re.compile(PESQUISA, re.I)
    pesq = [{"bloco": l["bloco"], "frase": l["frase"]} for l in linhas if rx_p.search(l["frase"])]
    print(f"  A6 frase de pesquisa: {len(pesq)}")
    for x in pesq:
        print(f"     {x['bloco']}: {x['frase'][:150]}")

    marcas = [{"bloco": l["bloco"], "frase": l["frase"]} for l in linhas if re.search(r"—|–|…|\.\.\.", l["frase"])]
    print(f"  Formato: travessão, meia-risca ou reticências em {len(marcas)} frases")
    for x in marcas[:8]:
        print(f"     {x['bloco']}: {x['frase'][:150]}")

    saida = caminho.with_name(caminho.stem + "_fala.json")
    saida.write_text(json.dumps({"arquivo": caminho.name, "palavras": total, "ppm": a.ppm, "blocos": tabela,
                                 "marcos": marcos, "chave": chave, "abertura": {"palavras": k0, "frase": linhas[0]["frase"]},
                                 "pontes": pontes, "atribuicoes": atr, "atribuicoes_por_mil": round(taxa, 1),
                                 "depoimento": dep, "repetidos": rep, "pesquisa": pesq, "marcas": marcas}, ensure_ascii=False, indent=1),
                     encoding="utf-8")
    print(f"\nGravado: {saida}")
    return 1 if marcas else 0


if __name__ == "__main__":
    sys.exit(main())
