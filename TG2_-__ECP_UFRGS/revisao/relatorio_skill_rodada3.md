# Relatorio da skill academic-writing-review: rodada 3

Rodada 3 (2026-11-26), modo diagnostico, as cegas: subagente sem contexto, copia de todos os capitulos sem as marcas do orientador (mesmas linhas dos .tex de 2026-11-26).
Pedido ao subagente: criterios A a Q da skill e, alem disso, "Clarity" (termo ou simbolo sem definicao, escolha sem razao, frase ambigua, termo impreciso de telecom/hardware).
Numeros dos comentarios = campo "n" do comentarios.json (76 threads).

## Resultado

Comentarios novos (1 a 27, 52, 70 a 76), feitos sobre o mesmo texto que a skill leu: 35 threads, das quais 3 fora do alcance (ref quebrada so no Overleaf).
- pegou o mesmo problema: 5 (2 deles em outro lugar do texto)
- parcial (mesmo trecho, outro problema ou parte dele): 5
- nao pegou: 22

Comentarios antigos (28 a 51, 53 a 69): o texto ja foi revisado depois deles (rodadas 1 e 2 e correcoes em verde), entao a comparacao e menos justa.
- pegou: 6 | parcial: 5 | nao pegou: 30

O que a skill nao pega: trocas de palavra pontuais (wireless/mobile, has/can have, considered system), conteudo tecnico que so o especialista ve (FSK, ML, dataflow, ZF sem ruido, decoder), pedidos de justificativa de escolhas de projeto (daisy-chain, SER 10^-2, 256-QAM), e figuras e tabelas.
O que a skill acha alem do orientador: 60 de 91 itens fora dos paragrafos comentados. Entre eles, conflitos concretos: frase em portugues em RESULTADOS/setup_simulacao.tex:10, texto do leitor dentro de comentario em setup_simulacao.tex:13, semente 0 contra uma semente por realizacao, contagem de divisores, pior simbolo DM-RS (texto contra legenda), simbolos repetidos (I, N, A, T, beta).

## Comentarios novos

| n | Comentario | Skill | Onde |
|---|---|---|---|
| 1 | a matemática aqui é bem densa. Tive dificuldade de ver onde os Rij, com i!=j, foram usados | parcial | itens 20 a 23: notacao do BCD (R_cc, A, b, X_c, P); nao fala dos R_ij |
| 2 | essa tabela tá muuuito longe, precisa ficar mais próxima dessa referência a ela | nao | - |
| 3 | seria bom recapitular aqui o que é N, pelo menos | nao | - |
| 4 | o que é isso? | nao | - |
| 5 | why? | nao | - |
| 6 | maximum likelihood | nao | - |
| 7 | in general | nao | - |
| 8 | estranho explicar desse jeito, considerando que o que aparece na equação é Rn e não n | nao | - |
| 9 | costly, talvez? para não contradizer a discussão de complexidade da próxima frase | parcial | item 14: questiona a frase de complexidade, nao a palavra "complex" |
| 10 | tu não usou dataflow também? | nao | - |
| 11 | by a factor greater than the power increase | nao | - |
| 12 | nesse contexto aqui, não seria mais preciso chamar de thermal noise variance? | parcial | item 11: dois nomes para a potencia do ruido (N_0 e sigma^2), nao "variance" |
| 13 | by the channel decoder (é isso?) | parcial | item 7: "encoding" deveria ser "modulation"; nao fala do decoder |
| 14 | pq? e referência | nao | - |
| 15 | essa seção ficou com um problema, ela não está muito auto-contida. O que são Ac e bc,i (nã | pegou | item 21 (bcd-calculo.tex:12): A e b aparecem sem papel definido; outro lugar, mesmo problema |
| 16 | OFDM subcarriers | nao | - |
| 17 | isso vale para QAM e PSK (não é assim para FSK) | nao | - |
| 18 | que part? tá meio estranha essa frase | nao | - |
| 19 | In whis work, we consider N_PRB = ... | nao | - |
| 20 | mobile | nao | - |
| 21 | can have | nao | - |
| 22 | during the coherence time | pegou | item 2 (mesma frase): o que e reusado e por quanto tempo |
| 23 | , but none of them is used.. | nao | - |
| 24 | , as they offer.. | nao | - |
| 25 | considered system | nao | - |
| 26 | a larger increase (não podemos argumentar que é a máxima aceitável) | pegou | item 46 (formato.tex:6): 3 dB "acceptable" sem argumento; outro lugar, mesmo problema |
| 27 | assim, se tu quiser reorganizar esses dois parágrafos, eu sugiro: um pouco menos de detalh | pegou | itens 5 e 6: excesso de detalhe tecnico no paragrafo |
| 52 | aos quais a autora tem acesso | parcial | item 91: mesma frase, mas aponta o "Por isso", nao "tem" |
| 70 | ref quebrada | fora do alcance | ref quebrada so no Overleaf (bib desatualizado); a skill le o fonte |
| 71 | refs quebradas | fora do alcance | idem |
| 72 | refs quebradas | fora do alcance | idem |
| 73 | e o que isso significa e implica? | nao | - |
| 74 | seria bom reforçar, nesta seção, por que tu escolheu usar a inversa por Cholesky | nao | - |
| 75 | essa frase tá muito claude.. | nao | - |
| 76 | e o que é isso, por sua vez? | pegou | item 31: RLS sem extenso |

## Comentarios antigos

| n | Comentario | Skill | Onde |
|---|---|---|---|
| 28 | mas tu não escolheu os formatos na seção anterior? (4.5?) | nao | - |
| 29 | por quê? | nao | - |
| 30 | não entendi | parcial | item 58: mecanismo dos grupos e "copy" sem definicao; nao fala dos dois sentidos de cycle |
| 31 | isso aqui seria "Matrices in parallel"? Ou isso é o n? Não entendi o que é essa coluna | nao | - |
| 32 | "etapa" em português fica meio estranho.. | nao | - |
| 33 | essa figura tá confusa, ela mistura algo que parece ser um diagrama estrutural com um diag | nao | - |
| 34 | meio estranho isso aqui.. como assim? | nao | - |
| 35 | uma pergunta que pode aparecer: 5G prevê modulações bem mais densas (256-QAM, por exemplo) | nao | - |
| 36 | pq esse valor? justificar | nao | - |
| 37 | faz sentido abrir essa subseção? considerando que é mesmo assunto da anterior e que ela fi | nao | - |
| 38 | aqui quando tu fala configuration, tu te refere àquelas listas na tabela 4.2? Pro leitor,  | nao | - |
| 39 | o que é isso? 17 bit widths? Melhor chamar de bit widths (mas eu contei 18 na tabela 4.5) | pegou | item 48: "17 sizes" contra 18 na tabela |
| 40 | isso eu sinceramente não sei o que é.. são os negócios de rounding e saturation? melhor se | nao | - |
| 41 | não entendi: a initial sweep usou 16 ou 5? | parcial | item 48: nao diz quais 16 configuracoes; nao fala do 16 contra 5 |
| 42 | isso aqui não faz muito sentido pra parte imaginária, né? ser maior não significa precisar | pegou | item 49: a razao do max |part| vem depois da metrica |
| 43 | qual o modo utilizado para esses resultados? | nao | - |
| 44 | se a initial sweep fixou I=14 OU F=32, como temos configurações aqui com I != 14 E F != 32 | nao | - |
| 45 | como configurações são agrupadas? não entendi essa parte | nao | - |
| 46 | aqui não tá muito claro, a gente tinha conversado sobre como a gente não precisa satisfaze | nao | - |
| 47 | aqui tu tá assumindo que não tem nenhum tipo de paralelismo, nem mesmo pipeline, certo? tu | nao | - |
| 48 | aqui seria bom dizer algo como "We assume these operations can be done in parallel to the  | nao | - |
| 49 | talvez colocar "hand written by the author" para enfatizar que essa parte não é AI-generat | nao | - |
| 50 | não entendi muito bem aquele "next realization" ali.. aquilo está fechando for? se sim, nã | nao | - |
| 51 | não entendi isso: o ZF é uma simulação sem ruído? | parcial | item 40: "this" sem referente; nao a duvida do ZF sem ruido |
| 53 | importante acrescentar ao fim algo na linha de: Em todos os casos, a autora revisou os art | nao | - |
| 54 | não entendi isso aqui - ainda: em geral, vai ser mais importante (e justo) considerar os t | parcial | item 85: definicao de "best trade-off"; nao o "worst SNR increase" |
| 55 | não entendi isso aqui | nao | - |
| 56 | (configurations "X" and "Y") | nao | - |
| 57 | isso é *bem* contraintuitivo.. é importante explicar o porquê, ou pelo menos levantar uma  | nao | - |
| 58 | pra que isso? | nao | - |
| 59 | mobility profile é um bom nome, só lembra que antes tu chamou isso de test condition, se n | nao | - |
| 60 | por que o grupo 3 está antes do 2? | nao | - |
| 61 | não entendi o que tu tá querendo dizer nesse parágrafo | pegou | item 76: paragrafo nao explica por que o LMMSE em ponto flutuante impede a comparacao |
| 62 | como tu poderia colocar um alvo para isso, se tu não controla nada no BCD-MMSE float? Eu a | parcial | item 77: frase abrupta; nao o argumento de que nao ha o que controlar |
| 63 | tá estranha essa seção pq ela se chama resources per architecture mas tu discute também o  | nao | - |
| 64 | frase de claude... e não é inteiramente verdade, existe uma relação entre recurso e cycle  | pegou | item 80: "X, not Y" simplifica; o limite de ciclos influi |
| 65 | como se DSP estoura o limite na fig. 5.9 pro TDLB100-400? | nao | - |
| 66 | é muito interessante que as versões mais rápidas também consomem menos energia. Isso não é | nao | - |
| 67 | não entendi (frase de claude, também) | pegou | item 86: "X, not Y" sem mecanismo |
| 68 | aqui tem uma coisa que causa certa confusão: tu te refere às arquiteturas de hardware pela | pegou | padrao 3: arquiteturas chamadas ora pelo limite de ciclos, ora pela condicao de teste |
| 69 | não sei se entendi isso.. tu tá basicamente dizendo que a vazão é suficiente para atender  | nao | - |

## Aplicado em verde (2026-11-26)

Correcoes da skill em \textcolor{GREEN}{...}, so fora dos trechos rosa (\orient). As 76 marcas rosa ficaram identicas, byte a byte. Backup antes das trocas no scratchpad da sessao (bk_antes_green).
So entraram trocas locais com informacao que ja esta no texto (regras 8 e 9 do modo revisao da skill). Delecoes de frase redundante (itens 13, 16, 37) aparecem como a frase vizinha em verde.

- precisa de informacao da autora (razao, fato ou fonte): 29
- aplicado: 20
- reestruturacao (dividir paragrafo, mover frase, definir termo): 17
- rosa: 9
- troca de simbolo (afeta equacoes e trechos rosa): 6
- inconsistencia: conferir no codigo ou nos resultados: 4
- paragrafo que o professor pediu para reorganizar (#27): 2
- a autora decide: 2
- mantido por escolha: 2

| Item | Local | Criterio | Situacao |
|---|---|---|---|
| 1 | `INTRODUCAO.tex:24` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 2 | `INTRODUCAO.tex:31` | Clarity | rosa |
| 3 | `INTRODUCAO.tex:37` | Clarity | rosa |
| 4 | `INTRODUCAO.tex:40` | Clarity (technical precision) | precisa de informacao da autora (razao, fato ou fonte) |
| 5 | `INTRODUCAO.tex:42` | P | paragrafo que o professor pediu para reorganizar (#27) |
| 6 | `INTRODUCAO.tex:42` | Clarity | paragrafo que o professor pediu para reorganizar (#27) |
| 7 | `FUNDAMENTACAO/modelo-de-sistema.tex:42` | Clarity (technical precision) | aplicado |
| 8 | `FUNDAMENTACAO/dbp.tex:6` | Clarity (term clash) | aplicado |
| 9 | `FUNDAMENTACAO/simbolos.tex:24` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 10 | `FUNDAMENTACAO/multipercurso.tex:11` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 11 | `FUNDAMENTACAO/ioth-snr.tex:4 and :6` | Clarity (notation) | troca de simbolo (afeta equacoes e trechos rosa) |
| 12 | `FUNDAMENTACAO/covariancia.tex:31` | J | mantido por escolha (repeticao Introducao/Fundamentacao e esperada) |
| 13 | `FUNDAMENTACAO/equalizacao.tex:72` | G / J | aplicado |
| 14 | `FUNDAMENTACAO/equalizacao.tex:95` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 15 | `FUNDAMENTACAO/equalizacao.tex:102` | Clarity (precision) | aplicado |
| 16 | `FUNDAMENTACAO/amostras-tc.tex:8` | J | aplicado |
| 17 | `FUNDAMENTACAO/amostras-tc.tex:12 vs FUNDAMENTACAO/fig-dmrs-n.tex:6` | Clarity (inconsistency) | inconsistencia: conferir no codigo ou nos resultados |
| 18 | `FUNDAMENTACAO/amostras-tc.tex:12` | P | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 19 | `FUNDAMENTACAO/condicionamento.tex:18` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 20 | `FUNDAMENTACAO/bcd-calculo.tex:5` | Clarity (precision) | aplicado |
| 21 | `FUNDAMENTACAO/bcd-calculo.tex:12` | Clarity (forward reference) | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 22 | `FUNDAMENTACAO/bcd-calculo.tex:14` | Clarity | troca de simbolo (afeta equacoes e trechos rosa) |
| 23 | `FUNDAMENTACAO/bcd-calculo.tex:17 (caption)` | Clarity | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 24 | `FUNDAMENTACAO/inversao.tex:4` | Clarity (notation) | troca de simbolo (afeta equacoes e trechos rosa) |
| 25 | `FUNDAMENTACAO/inversao.tex:10` | Clarity (term) | aplicado |
| 26 | `FUNDAMENTACAO/modelo-de-canal.tex:13` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 27 | `FUNDAMENTACAO/fpga.tex:6` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 28 | `FUNDAMENTACAO/fpga.tex:23` | J / Clarity | aplicado |
| 29 | `FUNDAMENTACAO/fpga.tex:72` | Clarity (notation) | troca de simbolo (afeta equacoes e trechos rosa) |
| 30 | `FUNDAMENTACAO/fpga.tex:88` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 31 | `TRABALHOS_RELACIONADOS/trabalhos_decentralizado.tex:11 and :18` | Clarity | aplicado (so CSI; RLS esta em rosa (#76)) |
| 32 | `TRABALHOS_RELACIONADOS/cholesky.tex:14` | Clarity | mantido por escolha (a frase termina no \cite marcado em rosa (#70)) |
| 33 | `TRABALHOS_RELACIONADOS/inversao-metodos.tex:5` | Clarity (notation) | troca de simbolo (afeta equacoes e trechos rosa) |
| 34 | `TRABALHOS_RELACIONADOS/inversao-metodos.tex:5` | Clarity | rosa |
| 35 | `METODOLOGIA.tex:4` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 36 | `METODOLOGIA/configuracoes.tex:7 (caption)` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 37 | `METODOLOGIA/requisitos-tempo.tex:11` | J | aplicado |
| 38 | `METODOLOGIA/requisitos-tempo.tex:18 and METODOLOGIA/setup-hardware.tex:11` | Clarity (choice without reason) | precisa de informacao da autora (razao, fato ou fonte) |
| 39 | `METODOLOGIA/simulacao.tex:5` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 40 | `METODOLOGIA/simulacao.tex:43` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 41 | `METODOLOGIA/simulacao.tex:43` | Clarity (choice without reason) | precisa de informacao da autora (razao, fato ou fonte) |
| 42 | `METODOLOGIA/simulacao.tex:62` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 43 | `METODOLOGIA/setup-hardware.tex:15` | Clarity (choice without reason) | precisa de informacao da autora (razao, fato ou fonte) |
| 44 | `METODOLOGIA/setup-hardware.tex:38` | P / register (5.4) | aplicado |
| 45 | `METODOLOGIA/setup-hardware.tex:45` | Clarity (forward reference) | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 46 | `METODOLOGIA/formato.tex:6` | Clarity (choice without reason) | precisa de informacao da autora (razao, fato ou fonte) |
| 47 | `METODOLOGIA/formato.tex:11` | Clarity (term) | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 48 | `METODOLOGIA/formato.tex:35` | Clarity | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 49 | `METODOLOGIA/formato.tex:38` | Clarity (term and order) | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 50 | `METODOLOGIA/formato.tex:41` | Clarity | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 51 | `METODOLOGIA/formato.tex:72` | P | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 52 | `METODOLOGIA/formato.tex:107` | Clarity | aplicado |
| 53 | `METODOLOGIA/formato.tex:109` | Clarity | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 54 | `METODOLOGIA/formato.tex:111` | Clarity | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 55 | `METODOLOGIA/formato.tex:127` | P / Clarity | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 56 | `METODOLOGIA/arquiteturas-hardware.tex:3` | Clarity (choice without reason) | precisa de informacao da autora (razao, fato ou fonte) |
| 57 | `METODOLOGIA/arquiteturas-hardware.tex:3` | Clarity (precision) | aplicado |
| 58 | `METODOLOGIA/arquiteturas-hardware.tex:13` | Clarity | rosa (a primeira frase esta em rosa (#30)) |
| 59 | `METODOLOGIA/arquiteturas-hardware.tex:16` | G | precisa de informacao da autora (razao, fato ou fonte) |
| 60 | `METODOLOGIA/arquiteturas-hardware.tex:131` | Clarity (inconsistency) | inconsistencia: conferir no codigo ou nos resultados |
| 61 | `METODOLOGIA/arquiteturas-hardware.tex:167` | C | aplicado |
| 62 | `METODOLOGIA/arquiteturas-hardware.tex:169 and :171` | Clarity | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 63 | `METODOLOGIA/arquiteturas-hardware.tex:210` | Clarity | inconsistencia: conferir no codigo ou nos resultados |
| 64 | `METODOLOGIA/arquiteturas-hardware.tex:223 to 224` | Clarity (choice without reason) / K | precisa de informacao da autora (razao, fato ou fonte) |
| 65 | `METODOLOGIA/arquiteturas-hardware.tex:86` | Clarity (precision) | aplicado |
| 66 | `RESULTADOS/setup_simulacao.tex:10` | Clarity (untranslated) | a autora decide (frase em portugues; a traducao e da autora) |
| 67 | `RESULTADOS/setup_simulacao.tex:13` | Clarity (text lost) | a autora decide (texto do leitor dentro de comentario; confirmar se era para sair) |
| 68 | `RESULTADOS/setup_simulacao.tex:25` | J | precisa de informacao da autora (razao, fato ou fonte) |
| 69 | `RESULTADOS/setup_simulacao.tex:29` | Clarity (notation) | troca de simbolo (afeta equacoes e trechos rosa) |
| 70 | `RESULTADOS/setup_simulacao.tex:56` | Clarity (inconsistency) | inconsistencia: conferir no codigo ou nos resultados |
| 71 | `RESULTADOS/formatos.tex:62` | Clarity | aplicado |
| 72 | `RESULTADOS/formatos.tex:64` | P / I | aplicado |
| 73 | `RESULTADOS/formatos.tex:90` | Clarity (claim precision) | precisa de informacao da autora (razao, fato ou fonte) |
| 74 | `RESULTADOS/formatos.tex:98` | B / Clarity | aplicado |
| 75 | `RESULTADOS/formatos.tex:150` | P | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 76 | `RESULTADOS/formatos.tex:168` | Clarity | rosa |
| 77 | `RESULTADOS/formatos.tex:170` | Clarity | rosa |
| 78 | `RESULTADOS/formatos.tex:172` | Clarity | aplicado |
| 79 | `RESULTADOS/hardware.tex:58` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 80 | `RESULTADOS/hardware.tex:82` | G ("X, not Y") | rosa |
| 81 | `RESULTADOS/hardware.tex:84` | Clarity (claim without reason) | precisa de informacao da autora (razao, fato ou fonte) |
| 82 | `RESULTADOS/hardware.tex:126` | P | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 83 | `RESULTADOS/hardware.tex:191` | P | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 84 | `RESULTADOS/hardware.tex:209` | K / Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 85 | `RESULTADOS/compromisso.tex:73 vs :9 (caption)` | Clarity (term) | reestruturacao (dividir paragrafo, mover frase, definir termo) |
| 86 | `RESULTADOS/latencia-vazao.tex:37` | G ("X, not Y") | rosa |
| 87 | `RESULTADOS/latencia-vazao.tex:39` | Clarity | precisa de informacao da autora (razao, fato ou fonte) (sem fonte local que diga que IMT-2020 e o 5G) |
| 88 | `CONCLUSAO/conclusao.tex:14` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 89 | `CONCLUSAO/conclusao.tex:19` | Clarity (precision) | aplicado |
| 90 | `NOTA-SOBRE-IA.tex:10` | Clarity | precisa de informacao da autora (razao, fato ou fonte) |
| 91 | `NOTA-SOBRE-IA.tex:12` | Clarity (logic) | rosa |

## Cruzamento por paragrafo (automatico)

Item da skill no mesmo paragrafo (bloco entre linhas em branco) de um comentario:

- item 2 (Clarity) `INTRODUCAO.tex:31` -> comentario(s) [22], [23], [24]
- item 3 (Clarity) `INTRODUCAO.tex:37` -> comentario(s) [22], [23], [24]
- item 4 (Clarity (technical precision)) `INTRODUCAO.tex:40` -> comentario(s) [25]
- item 5 (P) `INTRODUCAO.tex:42` -> comentario(s) [26], [27]
- item 6 (Clarity) `INTRODUCAO.tex:42` -> comentario(s) [26], [27]
- item 9 (Clarity) `FUNDAMENTACAO/simbolos.tex:24` -> comentario(s) [18], [19]
- item 14 (Clarity) `FUNDAMENTACAO/equalizacao.tex:95` -> comentario(s) [9]
- item 31 (Clarity) `TRABALHOS_RELACIONADOS/trabalhos_decentralizado.tex:11` -> comentario(s) [76]
- item 32 (Clarity) `TRABALHOS_RELACIONADOS/cholesky.tex:14` -> comentario(s) [70]
- item 33 (Clarity (notation)) `TRABALHOS_RELACIONADOS/inversao-metodos.tex:5` -> comentario(s) [74]
- item 34 (Clarity) `TRABALHOS_RELACIONADOS/inversao-metodos.tex:5` -> comentario(s) [74]
- item 38 (Clarity (choice without reason)) `METODOLOGIA/requisitos-tempo.tex:18` -> comentario(s) [47]
- item 38 (Clarity (choice without reason)) `METODOLOGIA/setup-hardware.tex:11` -> comentario(s) [49]
- item 40 (Clarity) `METODOLOGIA/simulacao.tex:43` -> comentario(s) [51]
- item 41 (Clarity (choice without reason)) `METODOLOGIA/simulacao.tex:43` -> comentario(s) [51]
- item 48 (Clarity) `METODOLOGIA/formato.tex:35` -> comentario(s) [37], [38], [39], [40], [41]
- item 49 (Clarity (term and order)) `METODOLOGIA/formato.tex:38` -> comentario(s) [42]
- item 54 (Clarity) `METODOLOGIA/formato.tex:111` -> comentario(s) [45]
- item 55 (P / Clarity) `METODOLOGIA/formato.tex:127` -> comentario(s) [46]
- item 56 (Clarity (choice without reason)) `METODOLOGIA/arquiteturas-hardware.tex:3` -> comentario(s) [28], [29]
- item 57 (Clarity (precision)) `METODOLOGIA/arquiteturas-hardware.tex:3` -> comentario(s) [28], [29]
- item 58 (Clarity) `METODOLOGIA/arquiteturas-hardware.tex:13` -> comentario(s) [30]
- item 75 (P) `RESULTADOS/formatos.tex:150` -> comentario(s) [60]
- item 76 (Clarity) `RESULTADOS/formatos.tex:168` -> comentario(s) [61]
- item 77 (Clarity) `RESULTADOS/formatos.tex:170` -> comentario(s) [62]
- item 80 (G ("X, not Y")) `RESULTADOS/hardware.tex:82` -> comentario(s) [64]
- item 81 (Clarity (claim without reason)) `RESULTADOS/hardware.tex:84` -> comentario(s) [65]
- item 83 (P) `RESULTADOS/hardware.tex:191` -> comentario(s) [66]
- item 85 (Clarity (term)) `RESULTADOS/compromisso.tex:9` -> comentario(s) [54]
- item 86 (G ("X, not Y")) `RESULTADOS/latencia-vazao.tex:37` -> comentario(s) [67]
- item 87 (Clarity) `RESULTADOS/latencia-vazao.tex:39` -> comentario(s) [68]
- item 91 (Clarity (logic)) `NOTA-SOBRE-IA.tex:12` -> comentario(s) [52]

Itens sem comentario no paragrafo: 60 de 91.

## Relatorio completo

```text
STYLE DIAGNOSIS: academic-writing-review, DIAGNOSTIC mode only (no edits)

Scope and method
I applied criteria A to Q of the academic-writing-review skill (SKILL.md and references/stylistic-criteria.md), plus a "Clarity" label for places where a reader would get lost: undefined terms or symbols, choices given without a reason, ambiguous sentences, and imprecise telecom or hardware wording. I read every .tex/.TEX file under the scratchpad chapters/ folder in the requested order, and nothing else. I did not create or edit any file.
- I skipped comment lines, tables of numbers, verbatim code and figure code. Text inside \textcolor{GREEN}{...} was read as normal text.
- FUNDAMENTACAO/dbp-ruido.tex was read but not diagnosed. FUNDAMENTACAO_TEORICA.tex never \input's it. It is an old, half-Portuguese draft that repeats labels used elsewhere (eq:Rn_est, tab:n-maximo, subsubsec:estimacao-R), so it is dead text. If it is ever \input, those labels will clash.
- fig-prb-dmrs.tex and fig-dmrs-n.tex were diagnosed for their captions only.
- One exception to the comment rule: RESULTADOS/setup_simulacao.tex:13 starts with % but carries English prose meant for the reader (item 63).
- Line numbers are physical lines. Many paragraphs sit on one line, so several items share a line.
- Quotes do not cross \textcolor boundaries, so each one can be searched for verbatim.
- For "X, not Y" contrasts (criterion G), the skill asks the author to confirm that the dismissed factor Y really has no effect. The review cannot verify that.

FLAGGED SENTENCES

Chapter 1: Introduction
1. INTRODUCAO.tex:24 | Clarity | "requires the noise samples of all clusters" | The sentence does not say why this is a problem: each DU holds only its own samples. Without that, the gap BCD-MMSE fills is not motivated. | Add the consequence: a single DU cannot compute it alone.
2. INTRODUCAO.tex:31 | Clarity | "The result is used in all received symbols" | "The result" is G_c^-1, but what is reused across symbols is the equalizer W. The inverse is reused across BCD iterations. Mixing the two blurs the throughput argument made later. | Say what is reused and over what (iterations, then symbols).
3. INTRODUCAO.tex:37 | Clarity | "They offer higher computing efficiency and lower transfer latency than GPUs" | GPUs appear here for the first time with no context (why compare with GPUs at all?). | Mention first that earlier DBP work used GPUs, or drop the comparison.
4. INTRODUCAO.tex:40 | Clarity (technical precision) | "The accelerator uses Cholesky decomposition, which works with a non-diagonal noise covariance." | The reason is misplaced. Cholesky works because G_c is Hermitian positive definite, whatever the noise covariance. As written, it suggests that other methods fail under colored noise. | Give the actual property (Hermitian positive definite, exact).
5. INTRODUCAO.tex:42 | P | "First, a Python simulator selects the fixed-point format by the increase in Signal-to-Noise Ratio (SNR) relative to the 64-bit floating-point inversion, measured on the Symbol Error Rate (SER) curves" | One sentence defines two acronyms, the criterion, the reference and the measurement point. The reader has to untangle "increase in SNR ... measured on the SER curves". | Split it: define the SNR increase first, then say what it selects.
6. INTRODUCAO.tex:42 | Clarity | "Then, the accelerator is implemented with architectures for UEs of different mobility, that is, different movement speeds." | It is not clear how UE speed maps to an architecture. The link (speed, then coherence time, then cycle limit) only comes in the next sentence. | Put the coherence-time link in this sentence.

Chapter 2: Background
7. FUNDAMENTACAO/modelo-de-sistema.tex:42 | Clarity (technical precision) | "minimizing the detection error" / "according to the adopted encoding" | Not every equalizer minimizes an error (ZF does not). Mapping symbols to bits is demapping by modulation, not encoding. | Use "estimation error" (or drop it) and "modulation".
8. FUNDAMENTACAO/dbp.tex:6 | Clarity (term clash) | "such as custom ASICs, FPGAs, or DSPs" | Here DSP means a digital signal processor. In fpga.tex:4 and all of Results, DSP means the FPGA DSP block. | Write "digital signal processors" here.
9. FUNDAMENTACAO/simbolos.tex:24 | Clarity | "is the worst case for 5G NR, since the receiver processes each PRB" | The reason is incomplete. 275 PRBs is the worst case because each PRB needs its own inversion per coherence block. | State the load: one inversion per PRB.
10. FUNDAMENTACAO/multipercurso.tex:11 | Clarity | "This work calculates $T_c$ from the $f_D$ of the 3GPP test conditions for the FR1 and FR2 frequency ranges" | This is the first mention of "test conditions". Their names (TDLA30-5, TDLB100-400, HST350...) appear in Table n-maximo and amostras-tc.tex:12, but the naming scheme (delay profile, delay spread, Doppler) is never explained. The T_c formula is not given either. | Define the test conditions and their naming once, and give the T_c-from-f_D expression.
11. FUNDAMENTACAO/ioth-snr.tex:4 and :6 | Clarity (notation) | "where $N_0=\sigma^2$ is the thermal noise power" | Two symbols name one quantity. β is defined in covariancia.tex:14 as the power of each non-target UE, but in the IoTh it reads as the total interference power of r UEs. setup_simulacao.tex:29 then divides β by r. The reader cannot tell whether β is per UE or total. | Use one symbol for noise power and state whether β is per UE or total.
12. FUNDAMENTACAO/covariancia.tex:31 | J | "For simplicity, this work places the non-target UEs in the same cell as the target UEs" | This restates INTRODUCAO.tex:40 almost word for word. It is fine to keep it here, but one of the two can be shortened. | Keep it here and shorten the Introduction version, or the reverse.
13. FUNDAMENTACAO/equalizacao.tex:72 | G / J | "Thus, the minimization considers the different realizations of these variables, and not just a specific observation." | This restates the definition of the expected value given in the previous sentence. | Drop it or merge it into the previous sentence.
14. FUNDAMENTACAO/equalizacao.tex:95 | Clarity | "Both equalizers share the same asymptotic complexity" | Equation lmmse_solution contains R_n^-1, an M x M inversion. It is not clear why the cost is said to be dominated by a K x K inversion (O(K^3)). | Say under what assumption O(K^3) holds (R_n known or white), or qualify it.
15. FUNDAMENTACAO/equalizacao.tex:102 | Clarity (precision) | "reduces the average computational cost per symbol by a factor of" | "Reduces by a factor of 1/N_coh" says the opposite of what is meant. | "by a factor of N_coh" or "to 1/N_coh of".
16. FUNDAMENTACAO/amostras-tc.tex:8 | J | "The double-symbol DM-RS occupies two consecutive OFDM symbols at each position, with at most two positions per slot" | Line 5 already says that it "occupies two consecutive OFDM symbols at each position". | Keep only the new part (at most two positions, 4 symbols).
17. FUNDAMENTACAO/amostras-tc.tex:12 vs FUNDAMENTACAO/fig-dmrs-n.tex:6 | Clarity (inconsistency) | "Symbols 5 through 8 are the worst case under the TDLB100-400 condition" vs caption "Symbol 6 is the worst case of the slot" | The text and the caption name different worst cases. | Make them agree (for example, "symbols 5 to 8, such as symbol 6").
18. FUNDAMENTACAO/amostras-tc.tex:12 | P | "The number of samples for a given symbol corresponds to the maximum count of DM-RS REs found within an interval of duration $T_c$ that encompasses that symbol." | Together with the next sentence (minimum over symbols), the max-then-min rule is hard to follow without the figure. | Give the rule in two short steps, or point to Fig. dmrs-n before stating it.
19. FUNDAMENTACAO/condicionamento.tex:18 | Clarity | "The error in matrix inversion using a low number of bits increases with the condition number, and this number is linked to the ratio of interference to noise" | It does not say which matrix's condition number (R_n, R_cc or G_c). G_c is the one inverted in hardware. | Name the matrix.
20. FUNDAMENTACAO/bcd-calculo.tex:5 | Clarity (precision) | "with the covariance of the block-diagonal noise" | The noise is not block-diagonal. The algorithm uses a block-diagonal approximation of its covariance. Equation bdac also writes R_cc without a hat while line 12 uses \hat R_cc. | "with a block-diagonal approximation of R_n", and use one notation.
21. FUNDAMENTACAO/bcd-calculo.tex:12 | Clarity (forward reference) | "Finally, $\mathbf A_0^0$ is the sum of $\mathbf W_c^0\mathbf H_c$ of all DUs" | A and b are first explained in the Block Update subsection, which comes later. Here they appear with no role given. | Add a few words on what A and b are for, or move the sentence.
22. FUNDAMENTACAO/bcd-calculo.tex:14 | Clarity | "Bandwidth and computation also limit the number of iterations $T$." | "Bandwidth" here means the bandwidth of the links between DUs, which is not said. T also clashes with T_c and T_inv. | Say "link bandwidth between DUs", and consider another symbol.
23. FUNDAMENTACAO/bcd-calculo.tex:17 (caption) | Clarity | "BDAC-MMSE initialization: the sums of $\mathbf X_c$ go along the chain to DU 4, which inverts the $K \times K$ matrix and sends $\mathbf P$ to all DUs" | X_c, P and the acronym BDAC-MMSE are not defined in the text. | Define them in the prose, or use the prose notation (H_c^H R_cc^-1 H_c).
24. FUNDAMENTACAO/inversao.tex:4 | Clarity (notation) | "This work inverts $\mathbf A = \mathbf G_c$" | Bold A already names the BCD interaction variable (A_c, A_0^0) one subsection earlier. | Keep G_c, or use a letter that is not taken.
25. FUNDAMENTACAO/inversao.tex:10 | Clarity (term) | "After factoring, direct substitution solves $\mathbf F\mathbf F^{-1} = \mathbf I$ and gives $\mathbf F^{-1}$." | Methodology and Results call this step "forward substitution". | Use "forward substitution" throughout.
26. FUNDAMENTACAO/modelo-de-canal.tex:13 | Clarity | "A quasi-deterministic model follows fixed laws but includes some randomness, through noise or variability." | This is too vague to explain what QuaDRiGa does (deterministic geometry, random large-scale parameters). | Tie it to the geometry-plus-random-parameters description in simuladores.tex.
27. FUNDAMENTACAO/fpga.tex:6 | Clarity | "The number of LUTs of the XCU50 is in the middle of the UltraScale+ family" | Its relevance is not stated: is it meant to show that the results carry over to typical devices? | Give the reason in a few words, or drop it.
28. FUNDAMENTACAO/fpga.tex:23 | J / Clarity | "The design power is the dynamic power, caused by the activity of the circuit." | It introduces two names for one quantity, and only "dynamic" is used afterwards. | Mention Vivado's term "design power" once and use "dynamic power" from then on.
29. FUNDAMENTACAO/fpga.tex:72 | Clarity (notation) | "each of the next tasks ends one interval $I$ after the previous one" | Twenty lines earlier, I is the number of integer bits in <W, I>. I is also the identity matrix. | Use another symbol for the interval (for example, T_inv, as in Eq. restriction-flow).
30. FUNDAMENTACAO/fpga.tex:88 | Clarity | "shows a grid systolic array that computes the Gram matrix of $\mathbf H$" | The accelerator never computes the Gram matrix. The reader may wonder why this example is here. | Add a sentence saying that it illustrates the PE pattern later used in LU and substitution.

Chapter 3: Related Work
31. TRABALHOS_RELACIONADOS/trabalhos_decentralizado.tex:11 and :18 | Clarity | "extends RLS from one to several antennas per DU" / "spatial correlation and imperfect CSI with a star topology" | RLS and CSI are never written out. | Write each acronym out on first use.
32. TRABALHOS_RELACIONADOS/cholesky.tex:14 | Clarity | "A ZF detector uses a 28~nm ASIC unit that only factors the matrix, and another unit performs the substitution." | The subject is anonymous ("A ZF detector"), unlike the named detectors around it, and the table calls it "Gangarajaiah". | Name the work as the table does.
33. TRABALHOS_RELACIONADOS/inversao-metodos.tex:5 | Clarity (notation) | "writes an $N \times N$ matrix" / "uses only the $N$ values $1/D_i$" | Everywhere else, N is the number of noise samples. future-work.tex:7 uses M_c for the same statement. | Use M_c (or n) here.
34. TRABALHOS_RELACIONADOS/inversao-metodos.tex:5 | Clarity | "Like LDL, SDF-SGR avoids the square root and replaces the divisions with shifts" | "Like LDL" seems to cover both properties, but LDL does not replace divisions with shifts (Table comparativo says SDF-SGR has "no square root and no division"). The acronym SDF-SGR is not written out. | Separate the two properties and write the acronym out.

Chapter 4: Methodology
35. METODOLOGIA.tex:4 | Clarity | "to analyze the effect of the approximation used in the inversion module of the BCD-MMSE algorithm" | Background calls Cholesky exact. The approximation meant here is fixed-point quantization. | "the effect of fixed-point arithmetic in the inversion module".
36. METODOLOGIA/configuracoes.tex:7 (caption) | Clarity | "Second header row: field names of \texttt{Panel} in the code." | "Panel" is never introduced. The thesis does not otherwise expose code structure at this level. | Define it in a few words, or drop the row reference.
37. METODOLOGIA/requisitos-tempo.tex:11 | J | "This results in $N_{\text{PRB}}$ inversions per DU every $T_c$ with $N_{\text{PRB}}$ PRBs." | This repeats the previous sentence (one inversion per PRB per T_c). | Merge the two sentences.
38. METODOLOGIA/requisitos-tempo.tex:18 and METODOLOGIA/setup-hardware.tex:11 | Clarity (choice without reason) | "With a clock speed of 100 MHz" / "All circuits use a clock frequency of 100 MHz, or a period of 10 ns." | Every cycle limit depends on this value, but no reason is given anywhere. | State why 100 MHz was chosen (a design choice, timing margin, etc.).
39. METODOLOGIA/simulacao.tex:5 | Clarity | "Therefore, the simulation parameters follow that work, except where the text indicates otherwise." | The stated reason (that it was the first work on colored noise) does not by itself justify copying its parameters. The real reason is that this thesis evaluates that same algorithm, and that comparison is possible. | Give the actual reason.
40. METODOLOGIA/simulacao.tex:43 | Clarity | "The equalizers are calculated based on this." | "This" has no clear referent (the samples? the covariance? the symbols?). | Name it.
41. METODOLOGIA/simulacao.tex:43 | Clarity (choice without reason) | "This estimate is always subjected to Ledoit-Wolf shrinkage (Section~\ref{subsubsec:condicionamento-R}) before being used, even in cases where the estimate is already invertible." | It does not say why shrinkage is applied when it is not needed. The section reference also points to conditioning rather than estimation. | Give the reason (for example, the same treatment in every condition).
42. METODOLOGIA/simulacao.tex:62 | Clarity | "The program remains active throughout the simulation." | Its relevance is unclear (a persistent process? speed?). | Say why it matters, or drop it.
43. METODOLOGIA/setup-hardware.tex:15 | Clarity (choice without reason) | "a maximum of 5,952 DSP blocks and a maximum of 90\% of the LUTs" | 100% is used for DSPs but 90% for LUTs, with no reason given. | Give the reason (for example, routing margin).
44. METODOLOGIA/setup-hardware.tex:38 | P / register (5.4) | "The result of an operation with \texttt{ap\_fixed} types inherently possesses a sufficient number of bits" | The paragraph packs six ideas, and "inherently possesses", "employ", "reverting" and "utilize" are heavier than needed. | Split it into rule, consequence and choice, and use plain verbs ("has", "use", "returns to").
45. METODOLOGIA/setup-hardware.tex:45 | Clarity (forward reference) | "each use one pair of real dividers for each matrix computed in the same cycle" | "Matrices computed in the same cycle" (batches) only appear in the next section. At this point the reader has one matrix at a time. | Say "one pair of dividers", and add the batch case later.
46. METODOLOGIA/formato.tex:6 | Clarity (choice without reason) | "A 3~dB threshold serves as the maximum acceptable increase." | Why 3 dB is acceptable is not argued. The next sentence only says that it doubles the power. | Add the criterion or source behind "acceptable".
47. METODOLOGIA/formato.tex:11 | Clarity (term) | "Each size was tested across 35 combinations" | "Size" means a <W, I> word length here, but it means M_c in setup-hardware.tex:20 and the matrix size elsewhere. "Format" is the term used later. | Use "format" or "word length" consistently.
48. METODOLOGIA/formato.tex:35 | Clarity | "The initial sweep utilized the 16 configurations for which the floating-point SER curve reaches $10^{-2}$ within the $-10$ to $10$ dB range." / "each involving 17 sizes" | It does not say which 16 of the 24 qualify. Table varredura-inicial lists 9 + 9 = 18 sizes. The overlap that makes it 17 is explained only in a comment. | Name the excluded configurations, and say that <46,14> appears in both sweeps.
49. METODOLOGIA/formato.tex:38 | Clarity (term and order) | "This value is referred to here as the ``maximum $|$part$|$''." | Table gc-ponto-operacao calls it "Largest |part|". The reason for using this metric ("Larger elements necessitate a greater number of integer bits") comes three sentences after the metric. | Use one name, and give the reason first.
50. METODOLOGIA/formato.tex:41 | Clarity | "Configurations 2E and 2F exhibit the highest condition numbers (at the 99th percentile), whereas configuration 1A features the smallest eigenvalues (at the 1st percentile)." | Two different metrics are used to claim "extremes of precision", without saying which one drives the fractional bits. In the table, 1A also has the lowest condition number, which seems to contradict "extreme". | Say which metric matters and why both extremes are covered.
51. METODOLOGIA/formato.tex:72 | P | "The integer and fractional parts with the lowest occupancy were chosen in each configuration and test condition, with an SNR increase of up to 3 dB and of up to 0.1 dB, in 1 and in 4 iterations." | Four selection dimensions sit in one clause. It is hard to see how this gives exactly 10 formats. | Split it, or point to Table formatos-origem as the result of the rule.
52. METODOLOGIA/formato.tex:107 | Clarity | "This can change the most used resource and the best mode." | "This" refers vaguely to the two limitations listed before it. | Name the cause (for example, "Fixing one part and using few configurations can...").
53. METODOLOGIA/formato.tex:109 | Clarity | "BCD-MMSE already has a good result in SER with 1 iteration." | "Good" is not quantified, and the reason for dropping 4 iterations is split over three sentences. | Give the reference point (close to LMMSE, as in zhao2025jsac) in the same sentence.
54. METODOLOGIA/formato.tex:111 | Clarity | "The circuit has only one mode." | The intended meaning is that the quantization and overflow mode is fixed at synthesis. As written, it is cryptic. | Say that.
55. METODOLOGIA/formato.tex:127 | P / Clarity | "also with only the configurations with an IoTh of 10~dB" | The final clause adds a second selection set to an already long paragraph about the SNR grid. | Make it a separate sentence.
56. METODOLOGIA/arquiteturas-hardware.tex:3 | Clarity (choice without reason) | "The automatic loop pipelining feature was disabled in all versions" | No reason is given, although this choice defines the baseline. | Add the reason (a controlled baseline).
57. METODOLOGIA/arquiteturas-hardware.tex:3 | Clarity (precision) | "the module does not track the arrival of the matrices at each $T_c$" | "Track" is imprecise. The meaning is that it cannot keep pace with (sustain) the arrival rate. | "cannot keep pace with".
58. METODOLOGIA/arquiteturas-hardware.tex:13 | Clarity | "Groups of these matrices are processed in alternating cycles when the number of matrices per cycle is less than $n$." / "Each copy has its own dedicated memory bank, though it may share operators with the others." | "Copy" (of the loop body) is not defined here. The alternating-group mechanism only becomes clear with Fig. hw-lotes. | Define "copy", and refer to the figure.
59. METODOLOGIA/arquiteturas-hardware.tex:16 | G | "The goal was to stay below the cycle limit, not to reach it exactly." | The contrast does not explain anything (why not aim for the limit?). "Trial and error" gives no criterion either. | Say what was traded off (for example, the smallest n that meets the limit), or drop the contrast.
60. METODOLOGIA/arquiteturas-hardware.tex:131 | Clarity (inconsistency) | "there is a single divider in each step, shared by the copies" | setup-hardware.tex:45 says one pair of real dividers per step, and hardware.tex:42 counts "the 4 dividers". The counts look inconsistent. | Count in the same unit everywhere (complex divider or real pair).
61. METODOLOGIA/arquiteturas-hardware.tex:167 | C | "is nested within a pipelined loop, which HLS unrolls into" | "Which" seems to attach to the pipelined loop, but the k-loop is the one unrolled. | Rephrase so that the k-loop is the subject of "unrolls".
62. METODOLOGIA/arquiteturas-hardware.tex:169 and :171 | Clarity | "following the same sequence as the unoptimized version, with each cycle computing a complete sum" / "with a cycle offset corresponding to the iteration size" | Both phrases are hard to picture without the figure, and "iteration size" is not defined. | Explain the offset in cycles, and tie it to Fig. hw-sistolico.
63. METODOLOGIA/arquiteturas-hardware.tex:210 | Clarity | "These matrices come only from configurations 1A--1H in the $16 \times 16$ circuit." | QPSK was excluded in the previous paragraph, so the set is really 1A, 1B, 1E and 1F. Group 3, also 16 x 16, is excluded with no reason given. | List the actual configurations and give the reason for leaving out group 3.
64. METODOLOGIA/arquiteturas-hardware.tex:223 to 224 | Clarity (choice without reason) / K | "Energy per inversion is defined as the dynamic power multiplied by the average time required for an inversion." / "Static power is the total power minus the dynamic power." | It does not say why static power is left out of the energy. The last sentence reads as an afterthought. | Give the reason for excluding static power, and place the definition before it is used.
65. METODOLOGIA/arquiteturas-hardware.tex:86 | Clarity (precision) | "with each step assigned to a specific matrix" | This suggests a fixed assignment. In fact, each step works on a different matrix at a given time. | "each step working on a different matrix at the same time".

Chapter 5: Results
66. RESULTADOS/setup_simulacao.tex:10 | Clarity (untranslated) | "Como em \cite{zhao2025jsac}, o sistema tem uma única célula, e os $r$ UEs interferentes são sorteados na mesma área que os UEs alvo." | This Portuguese sentence sits in an English chapter. | Translate it.
67. RESULTADOS/setup_simulacao.tex:13 | Clarity (text lost) | "The distance is sampled such that the UE density remains uniform across the entire area." | These three sentences follow a % on a comment line, so LaTeX drops them. The printed text then never explains how positions and channels are generated per realization. | Move them out of the comment.
68. RESULTADOS/setup_simulacao.tex:25 | J | "The SNR depends solely on the ratio between the symbol energy $E_s$ and the thermal noise power $\sigma^2$" | The SNR is that ratio by definition (Eq. snr). What the parameter actually selects is left unclear. | Say what the parameter excludes (for example, interference is not counted in the SNR).
69. RESULTADOS/setup_simulacao.tex:29 | Clarity (notation) | "The power $\beta$ of each interferer is divided by $r$" | This conflicts with covariancia.tex:14 ("The non-target UEs transmit with power β") and leaves the IoTh formula ambiguous (see item 11). | Define one total and one per-UE quantity.
70. RESULTADOS/setup_simulacao.tex:56 | Clarity (inconsistency) | "The random number generator seed was set to 0" | simulacao.tex:30 says "Every realization uses its own unique random seed." | Say which generator uses seed 0 and which uses one seed per realization.
71. RESULTADOS/formatos.tex:62 | Clarity | "This goes up to $\langle 28,12\rangle$ in 2G and 2H" | "This" refers to the increase staying above 3 dB. Combined with "remain below 3 dB from <24,12>", the comparison is hard to follow. | Name the subject ("The increase stays above 3 dB up to...").
72. RESULTADOS/formatos.tex:64 | P / I | "causing $\hat{\mathbf R}_{cc}$ to increase as well" | The causal chain runs over six sentences linked by "Thus / Consequently / also". "A matrix increases" is imprecise (its elements grow). | Shorten the chain to its steps, and say "its elements grow".
73. RESULTADOS/formatos.tex:90 | Clarity (claim precision) | "This suggests that the cluster size also influences the format, in addition to the total number of antennas." | Group 3 has the same M as group 2 but the same format as group 1. The data point to cluster size rather than M, so "in addition to" understates the finding. | State the comparison: same M, different M_c, different format.
74. RESULTADOS/formatos.tex:98 | B / Clarity | "Thus, the primary factor driving the divergence between BCD-MMSE and LMMSE across the three groups depends on the modulation scheme." | The nominal "the primary factor ... depends on" is hard to parse. "In one 3~dB format of each group" in the next sentence is also unclear. | "Which factor dominates depends on the modulation." Then list the cases.
75. RESULTADOS/formatos.tex:150 | P | "The ZF performance remains unchanged by the format and is included in the plots as a worst-case reference" | One paragraph explains the figure layout, rows, columns, criteria, ZF and an appendix pointer. | Move part of the layout description into the caption.
76. RESULTADOS/formatos.tex:168 | Clarity | "So the plots do not show how the IoTh changes the LMMSE compared with the BCD-MMSE." | It is unclear why floating-point LMMSE stops the plots from showing the effect of IoTh. The "However" that follows does not resolve this. | Give the actual reason (for example, the bands mix IoTh values), or drop it.
77. RESULTADOS/formatos.tex:170 | Clarity | "No target was set for the SNR increase of BCD-MMSE over LMMSE." | This is abrupt, and the next sentence still measures against 3 dB. | Say why 3 dB is shown as a reference anyway.
78. RESULTADOS/formatos.tex:172 | Clarity | "It exceeds the limit for nearly all matrices at $-10$~dB" | "It" could be the median or the largest element. | "The largest element exceeds...".
79. RESULTADOS/hardware.tex:58 | Clarity | "In TDLB100-400, the banks are smaller, and HLS implemented some of them in LUTs" | It does not say why the banks are smaller (more banks hold the same data). | Give the cause.
80. RESULTADOS/hardware.tex:82 | G ("X, not Y") | "Resource usage follows the architecture, not the cycle limit." | The contrast oversimplifies. The cycle limit is what selects the architecture, and the sentences that follow show partial dependences. Please confirm that the cycle limit has no direct effect on resources. | State the mechanism: the limit picks the technique, and usage jumps with the technique, not in proportion to the limit.
81. RESULTADOS/hardware.tex:84 | Clarity (claim without reason) | "This interval is the same in all formats in systolic arrays, while it increases with the format in other architectures." | No reason is given. A likely candidate is divider depth growing with word size (line 19) while the systolic schedule is fixed. | Give the cause in a few words.
82. RESULTADOS/hardware.tex:126 | P | "In systolic arrays, the memories between steps use 12 to 19\% of the dynamic power, compared to 10\% or less in the other test conditions." | The paragraph combines figure reading, appendix pointers, bar grouping, dominance, the 32 x 32 case and memory power. | Split off the memory-power point.
83. RESULTADOS/hardware.tex:191 | P | "Consequently, a technique that increases power will only reduce energy if the time per inversion decreases even more significantly." | One paragraph covers the definition, the rule, three architecture cases and the 32 x 32 case. | Split by architecture group.
84. RESULTADOS/hardware.tex:209 | K / Clarity | "Thus, the dynamic power follows the parallelism of the architecture" | This mostly restates the section. "Parallelism" is used as an explanatory variable but never measured (matrices per cycle? PEs?). | Define parallelism (for example, matrices per cycle times PEs), or drop the summary.
85. RESULTADOS/compromisso.tex:73 vs :9 (caption) | Clarity (term) | "The circles mark the format with the lowest power within each limit" vs "Best trade-off format in each test condition" | The table's "best trade-off" is defined only later, in the text, as lowest power within the limit. | Use the same definition in the caption.
86. RESULTADOS/latencia-vazao.tex:37 | G ("X, not Y") | "The sample collection is set by the estimation method, not by the hardware" | It asserts the cause without the mechanism. The next sentence gives the formula, but the slot duration (0.5 ms at 30 kHz, 0.125 ms at 120 kHz) is never stated, so the 2 ms and 0.5 ms values cannot be checked. Please confirm that the hardware has no effect on collection time. | Lead with the formula and the slot duration, and drop the contrast.
87. RESULTADOS/latencia-vazao.tex:39 | Clarity | "The ITU-R expects that IMT-2020 can offer a latency of 1~ms over the air interface" | IMT-2020 is not defined (the reader knows "5G"). | Write "IMT-2020 (the ITU-R term for 5G)".

Chapter 6: Conclusions
88. CONCLUSAO/conclusao.tex:14 | Clarity | "A format smaller than the group format is sometimes sufficient" / "the format changes power and energy less than the architecture does" | "Group format" is not a defined term. The architecture is set by the test condition, not freely chosen, so "changes less than the architecture" needs framing. | "the format chosen for the whole group". Frame the architecture as following from the test condition.
89. CONCLUSAO/conclusao.tex:19 | Clarity (precision) | "with formats within 3~dB and within 0.1~dB of the floating-point SER" | The thresholds are SNR increases at SER = 10^-2, not distances "of the SER". | "within 3 dB and 0.1 dB SNR increase at SER = 10^-2".

Note on AI (Portuguese)
90. NOTA-SOBRE-IA.tex:10 | Clarity | "A autora escolheu o tema, o escopo e o artigo base." | "Artigo base" is not identified for the reader, and the author's own convention avoids this phrase elsewhere. | Name the article (Zhao et al.) or rephrase.
91. NOTA-SOBRE-IA.tex:12 | Clarity (logic) | "Por isso, só entram citações de documentos que a autora tem." | "Por isso" links fixing errors to a citation policy, but the causal link is implicit. "calcular um tempo com a média errada de ciclos" is also vague. | Make the link explicit (for example, "Para evitar referências inventadas, ...").

Patterns
1. Chains of sentence-initial connectors (I). "Consequently", "Thus" and "Therefore" open a large share of sentences, mostly in Methodology and Results. Examples: simulacao.tex:30, :45, :64; setup-hardware.tex:38; condicoes-teste.tex:34; arquiteturas-hardware.tex:3, :13, :55; formatos.tex:64; hardware.tex:22, :46, :191; plus "As a result" in hardware.tex:21, :34, :60. Many of these links are already clear from the order of the sentences.
2. Heavier vocabulary in Methodology and Results (5.4). Background uses plain verbs. Methodology and Results shift to "utilize", "employ", "necessitate", "exhibit", "features", "possessing", "inherently possesses", "encompasses", "subjected to". See simulacao.tex:43, setup-hardware.tex:38, formato.tex:35/38/41, arquiteturas-hardware.tex:167, hardware.tex:19, formatos.tex:96/150. The register changes between chapters.
3. Architectures named by test condition or by cycle limit. Methodology names architectures by cycle limit ("the 606-cycle limit", "the 151 and 113-cycle limits"). Results names them by test condition ("the throughput of TDLA30-5", "LUT usage of TDLA30-75"). The cholesky.tex table uses condition names as "Work" rows. A reader has to keep Table hw-arquiteturas open to translate. Pick one naming (for example, "the TDLA30-75 architecture") and state the mapping once.
4. Notation clashes:
   - I: integer bits, interval, identity.
   - N: noise samples vs matrix order in inversao-metodos.tex.
   - A: G_c vs interaction variable.
   - n: noise vector, batch size, task count.
   - T: iterations, T_c, T_inv.
   - β: per UE or total.
   - N_0 = σ²: two symbols for one quantity.
   - R_cc with and without a hat; \hat R vs \hat R_n.
   - Term pairs: "direct" vs "forward" substitution, "size" vs "format", "maximum |part|" vs "largest |part|", "design" vs "dynamic" power, DSP processor vs DSP block.
5. Terms used without definition: test-condition names and their naming scheme, CSI, RLS, SDF-SGR, IMT-2020, BDAC-MMSE, X_c, P, "Panel", "copy" (of the loop body), "group format", "parallelism", slot duration. Most matter because later numbers depend on them.
6. Choices given without a reason: 100 MHz clock, the 90% LUT cap, automatic pipelining disabled, Ledoit-Wolf always applied, static power excluded from energy, test matrices from group 1 only, 3 dB as "acceptable". Each needs only a short clause.
7. "X, not Y" corrective contrasts (G): hardware.tex:82 and latencia-vazao.tex:37 assert a cause without its mechanism. arquiteturas-hardware.tex:16 explains nothing. The other "rather than" and "not" contrasts (hardware.tex:22, formatos.tex:62, conclusao.tex:17) are backed by the surrounding text and can stay.
8. Repeated citation formula: "as also happens in \cite{zhao2025jsac}" at formatos.tex:64, :66 and :96. One comparison sentence per group would avoid the refrain.
9. Same paragraph template across the hardware subsections (E/O): technique changes X, "As a result, the throughput is a to b times...", then "X usage increases from p to q% (r to s times)". This repeats in each subsection of hardware.tex (lines 21, 34, 46, 60), with dense number strings. A small summary table, with the text keeping only the mechanism, would read better.
10. Inconsistencies between places that describe the same thing: worst-case DM-RS symbol (text vs caption), divider count (single vs pair vs 4), seed (0 vs per realization), and test-matrix configurations (1A to 1H vs QPSK excluded). These are the places a careful reader is most likely to stop.
11. Untranslated or hidden text: Portuguese prose at setup_simulacao.tex:10, reader-facing prose inside a comment at setup_simulacao.tex:13, and the unused draft dbp-ruido.tex with duplicate labels.
```
