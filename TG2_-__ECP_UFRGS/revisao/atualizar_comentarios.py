"""Baixa os comentarios do Overleaf e mantem o numero de cada thread.

O numero n fica preso ao threadId: threads ja conhecidas (em comentarios.json)
mantem o n; threads novas recebem os proximos numeros, na ordem do olcli.
Nenhuma thread perde o numero, mesmo se sumir do Overleaf.

Uso (na pasta TG2_-__ECP_UFRGS):
    python3 revisao/atualizar_comentarios.py            # baixa do Overleaf
    python3 revisao/atualizar_comentarios.py bruto.json # usa um export ja baixado
"""
import json, re, subprocess, sys, glob, datetime, os

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
ARQ = R + 'comentarios.json'
MD = R + 'revisao/comentarios_orientador.md'

if len(sys.argv) > 1:
    bruto = json.load(open(sys.argv[1]))
else:
    saida = subprocess.run(['olcli', '--timeout', '120000', 'comments', 'list', '--status', 'all',
                            '--context', '5', '--json'], cwd=R, capture_output=True, text=True, check=True)
    bruto = json.loads(saida.stdout)

atual = json.load(open(ARQ)) if os.path.exists(ARQ) else []
num = {t['threadId']: t['n'] for t in atual}
assert len(set(num.values())) == len(num), 'numeros repetidos em comentarios.json'
prox = max(num.values(), default=0) + 1

por_id = {t['threadId']: t for t in atual}
novas, mudaram = [], []
for t in bruto:
    tid = t['threadId']
    if tid not in num:
        num[tid] = prox; prox += 1; novas.append(num[tid])
    else:
        a = por_id[tid]
        if len(a['messages']) != len(t['messages']) or a['resolved'] != t['resolved']:
            mudaram.append(num[tid])
    t2 = {'n': num[tid]}; t2.update({k: v for k, v in t.items() if k != 'n'})
    por_id[tid] = t2
sumiram = sorted(num[tid] for tid in num if tid not in {t['threadId'] for t in bruto})

lista = sorted(por_id.values(), key=lambda t: t['n'])
json.dump(lista, open(ARQ, 'w'), ensure_ascii=False, indent=2)

# local atual de cada marca \orient{n} / \orientmark{n} nos capitulos
pat = re.compile(r'\\orient(?:mark)?\{([0-9][0-9, ]*)\}')
local = {}
for p in sorted(set(glob.glob(R + 'chapters/**/*.tex', recursive=True) + glob.glob(R + 'chapters/*.TEX'))):
    for ln, linha in enumerate(open(p).read().split('\n'), 1):
        for m in pat.finditer(linha):
            for x in m.group(1).split(','):
                local.setdefault(int(x), '%s:%d' % (p[len(R + 'chapters/'):], ln))

# coluna Skill do md anterior (por n)
skill = {}
if os.path.exists(MD):
    for l in open(MD):
        m = re.match(r'\| (\d+) \| \w+ \| `[^`]*` \| (.*) \|$', l.rstrip('\n'))
        if m: skill[int(m.group(1))] = m.group(2)

st = lambda t: 'resolvido' if t['resolved'] else 'aberto'
L = ['# Comentarios do orientador', '',
     'Fonte: `comentarios.json` (export do Overleaf, %d threads, atualizado em %s por `revisao/atualizar_comentarios.py`).'
     % (len(lista), datetime.date.today().isoformat()),
     'O numero `n` (campo `"n"` do json) fica preso ao `threadId` e e o mesmo da marca magenta `[n]` no PDF (`\\orient{n}{...}`). Threads novas recebem os proximos numeros.',
     'Local = posicao atual da marca no repositorio ("sem marca" = ainda nao marcada no .tex).',
     '"Skill" = itens de `relatorio_skill_rodada2.md` no mesmo paragrafo (mesma linha do .tex).', '',
     '| n | Status | Local | Skill |', '|---|---|---|---|']
for t in lista:
    n = t['n']
    L.append('| %d | %s | `%s` | %s |' % (n, st(t), local.get(n, 'sem marca: ' + t['path'] + ':' + str(t['line'])), skill.get(n, '-')))
for t in lista:
    n = t['n']
    L += ['', '## %d. `%s`' % (n, local.get(n, t['path'] + ':' + str(t['line']))), '', '**Status:** %s' % st(t), '',
          '**Data:** %s' % datetime.datetime.fromtimestamp(t['messages'][0]['timestamp'] / 1000).strftime('%Y-%m-%d %H:%M'), '',
          '**Trecho:** %s' % ' '.join(t['selectedText'].split()), '']
    L += ['- ' + ' '.join(m['content'].split()) for m in t['messages']]
    if skill.get(n, '-') != '-': L += ['', '**Skill (mesmo paragrafo):** itens %s' % skill[n]]
open(MD, 'w').write('\n'.join(L) + '\n')

print('threads: %d | novas: %s | com resposta ou status novo: %s | fora do Overleaf: %s'
      % (len(lista), novas or '-', mudaram or '-', sumiram or '-'))
sem = [t['n'] for t in lista if t['n'] not in local]
print('sem marca no .tex:', sem or '-')
