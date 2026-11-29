# Relatorio da skill academic-writing-review: rodada 2

Rodada 2 (2026-11-23), modo diagnostico, as cegas: subagente sem contexto, copia dos capitulos sem as marcas do orientador.
Skill ja com o criterio "X, not Y" (G). Pegou as duas frases do orientador (itens 111 e 119). Linhas = linhas dos .tex em 2026-11-23, antes das correcoes em verde.

## Cruzamento com os comentarios do orientador

Itens no mesmo paragrafo de um comentario (numero do comentario entre colchetes):

- item 54 (Q) `METODOLOGIA/simulacao.tex:43` -> comentario(s) [51]
- item 59 (Q) `METODOLOGIA/setup-hardware.tex:11` -> comentario(s) [49]
- item 62 (E) `METODOLOGIA/configuracoes.tex:1` -> comentario(s) [35]
- item 65 (J) `METODOLOGIA/requisitos-tempo.tex:43` -> comentario(s) [48]
- item 66 (J) `METODOLOGIA/formato.tex:4` -> comentario(s) [36]
- item 68 (D) `METODOLOGIA/formato.tex:38` -> comentario(s) [42]
- item 69 (B) `METODOLOGIA/formato.tex:38` -> comentario(s) [42]
- item 75 (Q) `METODOLOGIA/formato.tex:111` -> comentario(s) [45]
- item 76 (P) `METODOLOGIA/formato.tex:127` -> comentario(s) [46]
- item 77 (P) `METODOLOGIA/formato.tex:127` -> comentario(s) [46]
- item 80 (I) `METODOLOGIA/arquiteturas-hardware.tex:13` -> comentario(s) [30]
- item 90 (C) `RESULTADOS/formatos.tex:37` -> comentario(s) [56], [57]
- item 100 (I) `RESULTADOS/formatos.tex:168` -> comentario(s) [61]
- item 101 (J) `RESULTADOS/formatos.tex:170` -> comentario(s) [62]
- item 111 (G) `RESULTADOS/hardware.tex:82` -> comentario(s) [64]
- item 112 (J) `RESULTADOS/hardware.tex:191` -> comentario(s) [66]
- item 113 (A) `RESULTADOS/hardware.tex:191` -> comentario(s) [66]
- item 114 (J) `RESULTADOS/hardware.tex:191` -> comentario(s) [66]
- item 116 (N) `RESULTADOS/compromisso.tex:69` -> comentario(s) [55]
- item 117 (I) `RESULTADOS/compromisso.tex:69` -> comentario(s) [55]
- item 119 (G) `RESULTADOS/latencia-vazao.tex:37` -> comentario(s) [67]

Itens sem comentario do orientador no mesmo paragrafo: 102 de 123.

## Relatorio completo

```text
DIAGNOSTIC REPORT: academic-writing-review, diagnose mode

Scope and method
- I loaded the academic-writing-review skill in diagnose mode and applied the criteria in its Section 3 (A to Q). The skill does not point to a references/stylistic-criteria.md file, so I read nothing else.
- I read every .tex file under scratchpad/texto/chapters/ in full, in the order you gave. Comment lines, tables, verbatim code and figure code were skipped. Prose and captions were diagnosed.
- No file was created or edited.
- LINE is the line where the sentence sits in the source. Many paragraphs sit on a single physical line, so several items can share one line number.
- In the quotes, LaTeX math is shown without the $ signs and citations are shown as [cite]. The wording is otherwise exact.
- Following skill 2.1, I flagged only occurrences that impair the text. Legitimate technical lists, needed contrasts and standard roadmap sentences were left alone.

FLAGGED SENTENCES

INTRODUCTION
1. INTRODUCAO.tex:5 | L Generic introduction | "The evolution toward fifth-generation (5G) and sixth-generation (6G) wireless systems demands ever-increasing spectral efficiency and data throughput." | A stock opening with no information specific to this work.
2. INTRODUCAO.tex:6 | B Nominalization | "This demand drives the adoption of Massive Multi-User Multiple-Input Multiple-Output (MU-MIMO) as a key enabling technology." | "drives the adoption of" plus the cliche "key enabling technology"; a verb would be more direct.
3. INTRODUCAO.tex:31 | P Information overload | "A PRB is a group of 12 consecutive subcarriers, and a coherence block is the time and frequency region in which the channel remains approximately constant." | Two definitions with two citations are inserted in the middle of the BCD-MMSE argument, which breaks the line of reasoning.
4. INTRODUCAO.tex:40 | J Redundancy | "The accelerator uses Cholesky decomposition, which works with a non-diagonal noise covariance." | Cholesky was already introduced at line 36. The "which" clause gives a reason that explains nothing, since Cholesky depends on G_c being Hermitian positive definite, not on the covariance being non-diagonal. Ask the author to check the claim.
5. INTRODUCAO.tex:42 | P | "First, a Python simulator selects the fixed-point format by the increase in Signal-to-Noise Ratio (SNR) relative to the 64-bit floating-point inversion, measured on the Symbol Error Rate (SER) curves." | Three nested modifiers (by / relative to / measured on), with two acronym expansions inside.
6. INTRODUCAO.tex:42 | P | "Each architecture is sized to invert the G_c matrices of one DU, one per PRB, within the duration of the coherence block, before the next set of noise samples arrives." | Four qualifiers in a row; the last two say the same thing.
7. INTRODUCAO.tex:42 | E Syntactic uniformity | "Finally, the formats and the architectures are compared by SNR increase, power, and energy." | The paragraph runs First / Then / Each / The architectures are evaluated / Finally, and almost every sentence uses "is/are + participle". The rhythm is mechanical.

BACKGROUND
8. FUNDAMENTACAO/modelo-de-sistema.tex:3 | P | "All UEs use the same time and frequency resources simultaneously, and the BS needs to separate the signal from each one, received by each antenna of the Base Station into its own RF chain." | The tail participle attaches ambiguously. "same ... simultaneously" is redundant, and BS is spelled out again.
9. FUNDAMENTACAO/modelo-de-sistema.tex:3 | P | "The number of antennas M is usually much greater than K, and only the BS knows the channel [cite]." | Two unrelated claims are joined by "and".
10. FUNDAMENTACAO/modelo-de-sistema.tex:42 | J | "The goal of equalization is to estimate the vector s from y minimizing the detection error." | Repeats the first sentence of the paragraph and FUNDAMENTACAO_TEORICA.tex:22. It also comes after detection has already been introduced.
11. FUNDAMENTACAO/dbp.tex:6 | B | "The complexity of estimating the vector s grows with the number of antennas and poses a challenge for the MIMO system [cite]." | A nominal subject plus the vague "poses a challenge"; it does not say which cost grows.
12. FUNDAMENTACAO/dbp.tex:6 | C Stacked subordination | "In DBP, the M base-station antennas are partitioned into C clusters with M_c antennas, each cluster with a Distributed Unit (DU) with local radio-frequency circuitry and baseband processing fabric such as custom ASICs, FPGAs, or DSPs [cite]." | Three chained "with" phrases; hard to parse.
13. FUNDAMENTACAO/simbolos.tex:6 | J (also B) | "Information bits undergo digital modulation to be transformed into a signal that can be transmitted over a channel." | Restates line 2 ("Modulation defines how each group of bits is converted into a symbol") with a heavier construction ("undergo ... to be transformed").
14. FUNDAMENTACAO/simbolos.tex:24 | D Front-loaded clause | "Since the receiver processes each PRB, N_PRB = 275 is the worst case for 5G NR [cite]." | The fronted "since" clause does not give the actual reason (275 is the maximum number of RBs).
15. FUNDAMENTACAO/simbolos.tex:27 | K Redundant concluding sentence | "Therefore, only the uplink slots can carry the PUSCH in TDD." | Follows directly from the two previous sentences and adds nothing.
16. FUNDAMENTACAO/multipercurso.tex:4 | P | "The result is large-scale fading when path loss and shadowing, caused by large obstacles such as buildings or hills, are also taken into account [cite]." | The inserted participle and the "The result is ... when" frame blur the relation between small-scale and large-scale fading.
17. FUNDAMENTACAO/multipercurso.tex:10 | A Trailing participle | "As a user moves, the received signal undergoes a Doppler shift, causing variations in the communication channel." | The trailing "causing" restates the obvious consequence.
18. FUNDAMENTACAO/multipercurso.tex:10 | C | "The coherence time values in this work are determined using the f_D values specified in the test conditions established by 3GPP [cite] for the FR1 and FR2 frequency ranges." | A chain of participles: determined / specified / established.
19. FUNDAMENTACAO/covariancia.tex:4 | I Connector | "Therefore, its covariance is an M x M matrix with non-zero off-diagonal entries." | "Therefore" claims an inference the previous sentence does not support: reaching all antennas does not by itself imply correlation between antennas.
20. FUNDAMENTACAO/equalizacao.tex:27 | C | "Linear equalizers are linear filters and suboptimal alternatives to the ML detector whose complexity is independent of the constellation scheme employed." | Grammatically, "whose" attaches to the ML detector, the opposite of the intended meaning.
21. FUNDAMENTACAO/equalizacao.tex:47 | J | "Noise also passes through the filter, since it is not considered." | Repeats "without considering noise" from line 40.
22. FUNDAMENTACAO/equalizacao.tex:73 | J | "Thus, the minimization considers the different realizations of these variables, and not just a specific observation." | Over-explains the expected value, which the previous sentence already defined.
23. FUNDAMENTACAO/equalizacao.tex:96 | B | "The LMMSE equalizer leads to a slight increase in computational complexity compared with ZF, as it additionally requires estimating the noise covariance matrix R_n to compute the filter." | "leads to a slight increase in" could simply be "is slightly more complex than".
24. FUNDAMENTACAO/bcd.tex:3 | J | "The base station in the decentralized MIMO architecture is divided into C clusters, so that each cluster receives only the signals of its M_c antennas and does not have knowledge of the complete channel." | Re-explains the clustering already given in dbp.tex.
25. FUNDAMENTACAO/bcd.tex:3 | J | "Therefore, the equalization algorithm needs to be adapted to this architecture." | The next sentence says the same thing ("proposed to adapt the LMMSE to the decentralized MIMO architecture").
26. FUNDAMENTACAO/deteccao.tex:3 | B | "Comparing two equalizers involves examining the difference in the SNR required for both to achieve the same SER." | Stacked nominalizations ("Comparing ... involves examining the difference"). "corresponds to" also appears twice in the same paragraph.
27. FUNDAMENTACAO/rcc-local.tex:15 | O Uniform sentence length | "The diagonal elements (a=b) are the power in one antenna." | Part of a run of six short declaratives of similar length ("The receiver knows ... What remains ... Each element ... The diagonal ... The average ... The receiver performance ..."). The next sentence just restates Eq. Rn_est.
28. FUNDAMENTACAO/rcc-local.tex:30 | G Corrective contrast "X, not Y" | "The size of these results depends on the number of UEs K, and not on the number of antennas M [cite]." | Oversimplified: b_{c,i} is a set of N vectors of size K, so the data passed along also scales with N. Ask the author to check whether only K matters.
29. FUNDAMENTACAO/amostras-tc.tex:2 | I | "Thus, the estimate R_cc is unique per PRB within each coherence time." | Four sentences chained by Therefore / These / Thus. The argument reads as forced deduction.
30. FUNDAMENTACAO/amostras-tc.tex:5 | B | "The double-symbol DM-RS occupies two consecutive OFDM symbols at each position within the slot and allows for the differentiation of up to 12 UEs [cite]." | "allows for the differentiation of" could be "distinguishes up to 12 UEs".
31. FUNDAMENTACAO/amostras-tc.tex:8 | J | "The double-symbol DM-RS occupies 4 OFDM symbols, with a maximum of two positions per slot [cite]." | Restates line 5 with a different number (two symbols per position versus 4 symbols). A reader may see this as a contradiction.
32. FUNDAMENTACAO/amostras-tc.tex:12 | E | "The number of samples available for all symbols in the slot is the smallest of these values." | Three consecutive sentences open with "The number of samples ...".
33. FUNDAMENTACAO/amostras-tc.tex:12 | K | "Therefore, the number of samples available for all symbols is 24." | Repeats the previous sentence ("worst case ... with 24 samples").
34. FUNDAMENTACAO/condicionamento.tex:4 | E | "The rank of a matrix is the number of its non-zero singular values, and measures the amount of non-redundant information in matrices." | Mirrors the previous sentence exactly ("X is ..., and measures ...").
35. FUNDAMENTACAO/condicionamento.tex:11 | Q Fragmentation | "Singular matrices do not have an inverse." | A short sentence between a definition and its consequence; it could merge with either.
36. FUNDAMENTACAO/condicionamento.tex:14 | Q | "Ledoit-Wolf shrinkage renders the estimate invertible." | The problem-to-solution link with the previous sentence is left implicit; the reader has to infer why shrinkage appears here.
37. FUNDAMENTACAO/inversao.tex:4 | E | "A positive definite Hermitian matrix has all real and positive eigenvalues [cite]." | Part of six short "X is/has ..." definitional sentences in a row, each with its own citation.
38. FUNDAMENTACAO/inversao.tex:10 | J | "DU inverts G_c once and uses the inverse in all iterations (Section ...) [cite]." | Repeats bcd-calculo.tex:82, which appears just before in reading order.
39. FUNDAMENTACAO/modelo-de-canal.tex:3 | L | "Evaluating a massive MIMO system requires a model that represents the channel while capturing the key characteristics of an array with a large number of antennas." | A generic lead; the next sentence carries the content.
40. FUNDAMENTACAO/modelo-de-canal.tex:11 | C | "One example is the correlated Rayleigh fading model, which assumes frequency-flat fading, meaning all multipath components arrive at the antenna with the same delay." | A "which ..., meaning ..." chain.
41. FUNDAMENTACAO/modelo-de-canal.tex:12 | B | "They do not account for the environment's geometry and, therefore, do not cover the analysis of the channel's temporal evolution resulting from UE movement." | A nominal chain ("the analysis of the channel's temporal evolution resulting from").
42. FUNDAMENTACAO/modelo-de-canal.tex:13 | L | "These models strike a balance between the characteristics of stochastic and deterministic models." | A cliche lead with no content; the next sentence says what they do.
43. FUNDAMENTACAO/modelo-de-canal.tex:13 | G | "A quasi-deterministic model defines a process governed by fixed laws, yet one that incorporates a degree of randomness through noise and/or variability." | An elaborate "X, yet one that Y" contrast for a simple idea, with vague wording ("noise and/or variability").
44. FUNDAMENTACAO/simuladores.tex:3 | J | "The 3GPP has defined a geometry-based stochastic model for MIMO systems, which accounts for a combination of both Line of Sight (LoS) and Non-Line of Sight (NLoS) propagation paths." | "combination of both" is redundant, and LoS is expanded again one sentence after its definition.
45. FUNDAMENTACAO/simuladores.tex:3 | P | "This model integrates a deterministic layout of the MIMO system, including the locations of base stations (BS) and user equipment (UE), antenna orientation, the angular dependence of transmitted or received radio wave intensity, and subcarrier frequencies, with a set of large-scale random parameters derived from statistical distributions based on channel measurements." | A very long sentence. The main relation (integrates X with Y) is split by a four-item list, and acronyms are expanded again.
46. FUNDAMENTACAO/fpga.tex:70 | E | "Many tools call the interval throughput." | Part of seven short definitional sentences of the same shape. This one also clashes with the next sentence (larger interval = lower throughput), which confuses the reader.

RELATED WORK
47. TRABALHOS_RELACIONADOS/trabalhos_decentralizado.tex:17 | E | "The Groupwise Expectation Propagation (GW-EP) algorithm divides the users into groups and detects each group separately, in star and daisy-chain topologies [cite]." | Lines 11 to 17 repeat "The <name> algorithm/method <verb> ... [cite]" sentence after sentence. This is a list-like rhythm, though common in related work.
48. TRABALHOS_RELACIONADOS/lacuna.tex:78 | E | "None of the surveyed hardware works meets all three conditions of this work: ..." | The section both opens (line 1, "None of the hardware works derives ...") and closes with the same opening.

METHODOLOGY
49. METODOLOGIA.tex:4 | N Signposting | "This chapter describes the tools used and the tests performed for this work." | The paragraph announces the chapter twice: in this sentence and again in "The chapter begins by presenting ... It then covers ...".
50. METODOLOGIA.tex:4 | D | "Based on this analysis, the fixed-point formats for the inversion module, implemented on an FPGA, are selected." | The fronted phrase plus a mid-sentence participle push the verb to the end.
51. METODOLOGIA/simulacao.tex:5 | I | "Therefore, the simulation parameters follow that work, except where the text indicates otherwise." | Non sequitur: being the first such work does not justify following its parameters.
52. METODOLOGIA/simulacao.tex:30 | J | "Every realization uses its own unique random seed." | "own unique" is redundant. The author should also check it against "The random number generator seed was set to 0" (setup_simulacao.tex:56).
53. METODOLOGIA/simulacao.tex:41 | Q | "These points form the SNR grid." | A fragment that could be absorbed into the previous sentence.
54. METODOLOGIA/simulacao.tex:43 | Q | "The equalizers are calculated based on this." | A short sentence with a vague "this".
55. METODOLOGIA/simulacao.tex:45 | J | "Consequently, no DU requires access to the samples from any other DU." | Restates "using only the samples from its M_c antennas".
56. METODOLOGIA/simulacao.tex:45 | J | "This matrix is inverted using 64-bit floating-point arithmetic in the reference version of the BCD-MMSE; alternatively, it can be inverted using fixed-point arithmetic (Section ...)." | Repeats line 3.
57. METODOLOGIA/simulacao.tex:62 | B | "This code is compiled using g++ along with the ap_fixed header files from Vitis HLS 2026.1, with a separate compilation performed for each combination of format <W, I>, quantization mode, overflow mode (Table ...), and size M_c." | "with a separate compilation performed for" could be "compiled separately for".
58. METODOLOGIA/simulacao.tex:64 | I | "Consequently, the Symbol Error Rate (SER) is measured using the exact same inverse as that calculated by the hardware." | "Consequently" overstates what the previous sentence proves: it compares against the C-simulation, not the hardware. SER is also spelled out again.
59. METODOLOGIA/setup-hardware.tex:11 | Q | "Vitis HLS generates the module's RTL." | A fragment with a tense switch (present between past-tense sentences); could merge.
60. METODOLOGIA/setup-hardware.tex:13 | K | "Thus, the resource, timing, and power figures for this work are only for the module and come from the routed design in Vivado 2023.2." | Restates the paragraph's first sentence.
61. METODOLOGIA/setup-hardware.tex:38 | J | "Complex multiplication and division operations are explicitly implemented in the code, with a specific type defined for each intermediate value; thus, the bit-width of every intermediate value is explicitly set within the code." | The same idea twice within one sentence.
62. METODOLOGIA/configuracoes.tex:1 | E | "Table ... presents these configurations." | Follows "These configurations were adapted from ..."; the repeated frame could merge.
63. METODOLOGIA/condicoes-teste.tex:32 | B | "This work employs a double-symbol DM-RS, located at symbols 2, 3, 10, and 11 of each slot [cite], as it enables the differentiation of DM-RS signals among K = 8 or 12 UEs (Section ...)." | "enables the differentiation of" plus inflated "employs".
64. METODOLOGIA/requisitos-tempo.tex:11 | J | "This results in N_PRB inversions per DU every T_c with N_PRB PRBs." | Restates the previous sentence.
65. METODOLOGIA/requisitos-tempo.tex:43 | J | "The delay encompasses both the time spent waiting for samples and the latency of each inversion (i.e., the time elapsed from the start to the completion of an inversion)." | Latency was already defined in fpga.tex:70.
66. METODOLOGIA/formato.tex:4 | J | "This increase corresponds to the horizontal distance between the two SER curves, which is the standard method for comparing two schemes [cite]." | Repeats deteccao.tex:3. "which" also attaches to "distance", not to the comparison method.
67. METODOLOGIA/formato.tex:11 | B | "The first stage involved varying the integer and fractional parts separately, while keeping the other part fixed (Table ...)." | "involved varying" could be "varied". The same pattern appears in simulacao.tex:64 ("This process involved").
68. METODOLOGIA/formato.tex:38 | D | "From each matrix, the largest absolute value between the real and imaginary parts of the elements was taken, since the circuit stores the two parts separately." | The fronted source phrase plus a passive verb at the end make the sentence hard to follow.
69. METODOLOGIA/formato.tex:38 | B | "The 99th percentile of these values was used in each case to ensure that the overall ranking would not be disproportionately influenced by a few outlier matrices." | A wordy purpose clause; "so that a few outlier matrices do not dominate the ranking" says the same.
70. METODOLOGIA/formato.tex:41 | J | "With a limited number of bits, the rounding error in matrix inversion increases with the condition number [cite]." | Repeats condicionamento.tex:18.
71. METODOLOGIA/formato.tex:41 | A | "The matrix approaches a singular state when the smallest eigenvalue is very small, making the result more dependent on the fractional part (Section ...)." | The trailing participle carries a non-obvious causal claim that deserves its own sentence, and a source.
72. METODOLOGIA/formato.tex:72 | P | "The integer and fractional parts with the lowest occupancy were chosen in each configuration and test condition, with an SNR increase of up to 3 dB and of up to 0.1 dB, in 1 and in 4 iterations." | Four stacked qualifiers; the selection rule is hard to reconstruct.
73. METODOLOGIA/formato.tex:107 | Q | "This can change the most used resource and the best mode." | The vague "This" leaves the causal link implicit.
74. METODOLOGIA/formato.tex:109 | J | "Furthermore, the inverse of G_c is calculated once and used in all iterations, so the number of inversions does not change (Section ...)." | The fifth time this fact is stated (see the cross-cutting notes).
75. METODOLOGIA/formato.tex:111 | Q | "All configurations in a group use the same circuit." | Three short sentences ("The circuit has only one mode. Therefore, ... All configurations ..."), with the premise placed after the conclusion.
76. METODOLOGIA/formato.tex:127 | P | "When selecting the mode, the fixed-point simulation did not use the entire SNR grid, only the SNR values around the operating point, where the floating-point BCD-MMSE reaches SER = 10^-2: from the grid SNR just below this point up to 4--7 dB above it." | Fronted clause, contrast, relative clause and colon range in one sentence.
77. METODOLOGIA/formato.tex:127 | P | "With these results, the smallest format with all pairs within 3 dB and the smallest with all within 0.1 dB were chosen in each group, also with only the configurations with an IoTh of 10 dB (Section ...)." | The tail "also with only the configurations ..." makes it unclear that this is a second, separate selection.
78. METODOLOGIA/arquiteturas-hardware.tex:5 | P | "A specific architecture was developed for every case to meet the cycle limits of each test condition, only in 16 x 16, with Vitis HLS directives that reduce the interval between inversions." | "only in 16 x 16" is wedged mid-sentence and then repeated with its reason at line 7.
79. METODOLOGIA/arquiteturas-hardware.tex:11 | J | "The DU inverts 275 matrices G_c every T_c, one for each PRB (Section ...)." | Repeats requisitos-tempo.tex:11. The paragraph's last sentence ("The module must receive the 275 matrices ... within the duration T_c in all cases") says it once more.
80. METODOLOGIA/arquiteturas-hardware.tex:13 | I | "Consequently, some of these matrices are computed in the same cycle using loop unrolling." | Independence permits parallel computation; it does not cause it. "Consequently" is the wrong relation.
81. METODOLOGIA/arquiteturas-hardware.tex:167 | C | "LU decomposition, forward substitution, and inversion utilize systolic arrays: the k-loop, which iterates over a row or a summation, is nested within a pipelined loop, which HLS unrolls into M_c = 16 processing elements (PEs) (Section ...)." | Two chained "which" clauses, the second one ambiguous: it is the k-loop that is unrolled, not the pipelined loop.
82. METODOLOGIA/arquiteturas-hardware.tex:169 | A | "In forward substitution and inversion, each PE adds a term and passes the partial sum to the next PE, following the same sequence as the unoptimized version, with each cycle computing a complete sum." | Two trailing modifiers; the second (each cycle computes a complete sum) is the key fact and gets buried.
83. METODOLOGIA/arquiteturas-hardware.tex:171 | C | "The required row might still be within the pipeline during the final iterations of the LU decomposition and the initial iterations of the forward substitution, which are relatively short." | The referent of "which" is ambiguous.

RESULTS
84. RESULTADOS/setup_simulacao.tex:15 | J | "This work used the 3GPP_38.901_UMa_NLOS propagation scenario, which represents an urban macrocell (UMa) with no line-of-sight (NLoS) between the base station (BS) and the user equipment (UEs)." | BS, UE (and PRB in the next sentence) are spelled out again in chapter 5.
85. RESULTADOS/setup_simulacao.tex:19 | J | "The Python simulator reads the stored channels and runs the rest of the simulation flow." | Repeats line 2 almost word for word, including the four parameter groups.
86. RESULTADOS/setup_simulacao.tex:25 | I | "Thus, the power sigma^2 could be calculated based on the SNR to be simulated." | An "Accordingly ... Thus" chain over three sentences.
87. RESULTADOS/setup_simulacao.tex:27 | A | "The power of the UEs was also adjusted via channel normalization, defined by the parameter M2_Channel.normalization, ensuring that signals from UEs located at varying distances arrived at the BS with the same average power." | The purpose (the main information) sits in a trailing participle.
88. RESULTADOS/setup_simulacao.tex:29 | B | "This convention is governed by the parameter M5_Noise.beta_convention and follows the approach of averaging interference at each antenna, a method also employed in [cite]." | "is governed by", "follows the approach of" and "a method also employed in" all inflate a simple statement.
89. RESULTADOS/formatos.tex:5 | N | "For each group, the section presents the effect of the format on the SNR increase, the chosen formats, and how much of the increase over LMMSE comes from decentralization and how much from the format." | Lines 3 and 5 are two consecutive roadmap paragraphs ("Then, Section ... shows ... Section ... then shows ...").
90. RESULTADOS/formatos.tex:37 | C | "In contrast, this increase is significantly larger with QPSK, reaching 2.6 dB for the <18,8> format, which exceeds the increase due to decentralization." | A participle plus a "which" chain; the key comparison ends up in the last clause.
91. RESULTADOS/formatos.tex:62 | Q | "This goes up to <28,12> in 2G and 2H, while 1G and 1H remain below 3 dB from <24,12>." | A vague "This"; it should merge with the previous sentence.
92. RESULTADOS/formatos.tex:64 | Q | "These formats only gain fractional bits." | Part of four very short sentences in a row ("hardly changes ... only gain ... only decreases ... Therefore ...").
93. RESULTADOS/formatos.tex:64 | A | "Consequently, the combined noise and interference become stronger as the SNR decreases, causing R_cc to increase as well." | A trailing "causing"; the causal chain in the paragraph is already long.
94. RESULTADOS/formatos.tex:64 | A | "An IoTh of 20 dB results in ten times more noise-plus-interference than an IoTh of 10 dB at the same SNR, leading to even larger values for these elements." | A trailing "leading to", the same pattern as item 93 in the same paragraph.
95. RESULTADOS/formatos.tex:92 | A | "The increase for these cases remains nearly constant in subsequent formats up to <28,12>, similar to what is observed in group 2, only decreasing when two additional integer bits are introduced in the <28,14> format." | Two trailing modifiers; the decisive fact is in the last one.
96. RESULTADOS/formatos.tex:96 | A | "In Figure ..., decentralization yields a greater increase in SNR compared to group 2, bringing it closer to the levels seen in group 1." | A trailing participle with an ambiguous "it".
97. RESULTADOS/formatos.tex:96 | E | "The BCD-MMSE moves further from the LMMSE with more clusters, as also happens in [cite]." | The tail formula "as also happens in [cite]" appears three times in this section (lines 64, 66, 96).
98. RESULTADOS/formatos.tex:98 | B | "Thus, the primary factor driving the divergence between BCD-MMSE and LMMSE across the three groups depends on the modulation scheme." | A convoluted nominal subject ("the primary factor driving the divergence ... depends on"); it could say directly which effect dominates with each modulation.
99. RESULTADOS/formatos.tex:166 | A | "In group 3, the <30,14> format has two more integer bits than the <24,12> format, causing the plateau to end earlier." | Trailing "causing"; part of the recurring A pattern in Results.
100. RESULTADOS/formatos.tex:168 | I | "However, the groups with smaller clusters (groups 1 and 3) exhibit the greatest gap between the BCD-MMSE curves for IoTh values of 10 dB and 20 dB, particularly when using 16-QAM (Figures ...)." | After "So the plots do not show ...", the contrast that "However" announces is unclear.
101. RESULTADOS/formatos.tex:170 | J | "Considering only the configurations with an IoTh of 10 dB, the 3 dB formats feature 2 to 6 fewer bits (Table ...)." | Repeats line 129 ("2 to 6 bits smaller").
102. RESULTADOS/formatos.tex:172 | C | "16-QAM operates at higher SNRs, where such overflows occur less frequently, although the modulation scheme itself does not alter G_c (Section ...)." | "where ..., although ..." puts a key caveat in the third clause.
103. RESULTADOS/hardware.tex:10 | N | "Section ... analyzes the resources of each architecture, in the same order as Section .... Section ... compares the architectures and formats and shows which resource each one uses most. Section ... shows which inversion steps dominate ..., and Section ... shows the power and energy per inversion." | A roadmap following another announcement (line 8). There are also two more in this section (line 13, "In the following sections ...").
104. RESULTADOS/hardware.tex:21 | I | "As a result, the throughput of TDLA30-5 is 3.6 to 4.5 times that of the unoptimized version." | Every architecture subsection opens its results the same way ("As a result / Consequently, the throughput is ... times"). Items 104 to 106 and 108 are the same pattern.
105. RESULTADOS/hardware.tex:34 | I | "As a result, the throughput of the TDLA30-10 is 9.6 to 11.6 times that of the unoptimized version." | Same pattern.
106. RESULTADOS/hardware.tex:46 | I | "Consequently, the throughput is 55 to 73 times higher than that of the unoptimized version for the TDLA30-75, and 69 to 92 times higher for the TDLC300-100." | Same pattern.
107. RESULTADOS/hardware.tex:46 | P | "For the TDLA30-75, DSP utilization increases from 1.4-3.1% to 6.3-13.5% (4.0 to 4.5 times); LUT utilization rises from 0.5-1.0% to 3.7-9.0% (7.1 to 9.1 times); and BRAM utilization grows from 0.3-0.5% to 3.6-6.7% (10.7 to 16.4 times)." | Twelve numbers in one sentence. The appendix table already holds them, so the sentence could keep only the figure that supports the point.
108. RESULTADOS/hardware.tex:60 | I | "As a result, the throughput is 209 to 301 times that of the unoptimized version in TDLA30-300 and 417 to 553 times in TDLB100-400." | Same pattern as 104.
109. RESULTADOS/hardware.tex:60 | P | "In the TDLA30-300, DSPs increase from 1.4--3.1% to 28.6--63.1% (18.1 to 20.5 times), LUTs increase from 0.5--1.0% to 11.0--27.2% (22.8 to 26.3 times), and BRAMs increase from 0.3--0.5% to 20.0--35.0% (59.8 to 85.1 times)." | Same overload as 107; the next sentence (TDLB100-400) repeats it.
110. RESULTADOS/hardware.tex:42 | B | "Loop unrolling performs updates on several matrices per cycle in the TDLA30-75 and TDLC300-100: ..." | "performs updates on" could be "updates".
111. RESULTADOS/hardware.tex:82 | G | "Resource usage follows the architecture, not the cycle limit." | The X-not-Y contrast oversimplifies: each architecture was chosen because of its cycle limit, so the limit drives usage through the architecture, in steps. The numbers that follow describe the relation better than the slogan. Ask the author to check whether the cycle limit really has no effect.
112. RESULTADOS/hardware.tex:191 | J | "Energy is defined as the dynamic power multiplied by the time required for an inversion (Section ...)." | The definition from METODOLOGIA/arquiteturas-hardware.tex:223 and fpga.tex:27-29 is repeated. A short reminder is acceptable; the sentence that follows also repeats fpga.tex:29.
113. RESULTADOS/hardware.tex:191 | A | "In TDLA30-10, resource utilization remains nearly unchanged relative to TDLA30-5 (Section ...); however, the dataflow reduces the time per inversion, causing the energy to drop by half." | A trailing "causing" carries the main result.
114. RESULTADOS/hardware.tex:191 | J | "The unoptimized version for the 32 x 32 case utilizes approximately the same amount of resources as the 16 x 16 version; however, the time per inversion is longer, leading to an energy consumption approximately 6 times greater than that of the 16 x 16 version." | Repeats line 84, with a trailing "leading to".
115. RESULTADOS/hardware.tex:209 | K | "Thus, the dynamic power follows the parallelism of the architecture, and the energy per inversion among the optimized architectures is higher in those with less parallelism (TDLA30-5 and TDLA30-10)." | Restates lines 155 and 191; adds nothing.
116. RESULTADOS/compromisso.tex:69 | N | "This section concludes the analysis of formats and hardware with the trade-off between the SNR increase, power, and energy." | An announcement; the second sentence could open the section.
117. RESULTADOS/compromisso.tex:69 | I | "Therefore, a smaller format is sufficient in some conditions." | This is a result, not a consequence of the method described in the previous sentence. "Therefore" presents it as a deduction.
118. RESULTADOS/compromisso.tex:75 | J | "Nevertheless, the circles are the same for both metrics, because the format with the lowest power within the limit also has the lowest energy." | A circular explanation: the "because" clause restates the observation. The mechanism (similar interval across formats within one architecture) is missing.
119. RESULTADOS/latencia-vazao.tex:37 | G | "The sample collection is set by the estimation method, not by the hardware (Section ...)." | X-not-Y; the next sentence does give the mechanism (ceil(N/48) slots, limited to T_c), so it could lead instead. Ask the author to check whether the hardware has no effect at all (for example through buffering).

CONCLUSIONS
120. CONCLUSAO/conclusao.tex:17 | P | "Counting only collection and inversion, without the other BS tasks, only the two conditions with the shortest coherence time, which use systolic arrays, stay below the 1 ms latency expected by the ITU-R (Section ...)." | A fronted participle, an inserted "which" clause and a double "only" before the verb.
121. CONCLUSAO/future-work.tex:1 | J | "To this end, the delay analysis would need to account for the other BS tasks, the covariance estimation, the remaining stages of BCD-MMSE, and the data exchange between the DUs (Section ...)." | Repeats RESULTADOS/latencia-vazao.tex:45 almost word for word; a reference would be enough.

NOTE ON THE USE OF AI (Portuguese)
122. NOTA-SOBRE-IA.tex:8 | P | "O assistente ajudou a resumir as referências, a escrever e depurar o simulador e os scripts dos testes em ponto fixo, o código HLS e os scripts de síntese, implementação e potência." | A long list with ambiguous attachment: it is unclear whether "o código HLS e os scripts ..." are objects of "escrever e depurar".
123. NOTA-SOBRE-IA.tex:12 | I | "Por isso, só entram citações de documentos que a autora tem." | "Por isso" links badly: correcting the errors does not explain the citation rule. The intended link is "because the assistant proposed references from memory".

TOTALS
Total flagged sentences: 123.

Per criterion:
- A (trailing participles): 10
- B (nominalization): 13
- C (stacked subordination): 8
- D (front-loading): 3
- E (syntactic uniformity): 9
- F (rule of three): 0
- G (symmetrical / "X, not Y" contrast): 4
- H (dashes and parentheticals): 0
- I (connectors): 13
- J (redundant explanation): 27
- K (redundant concluding sentence): 4
- L (generic introduction): 3
- M (hedging): 0
- N (signposting): 4
- O (uniform sentence length): 1
- P (information overload): 15
- Q (fragmentation): 9

Per chapter:
- Introduction: 7
- Background (FUNDAMENTACAO_TEORICA + FUNDAMENTACAO/*): 39
- Related Work: 2
- Methodology: 35
- Results: 36
- Conclusions (conclusao + future-work): 2
- Note on AI: 2

CROSS-CUTTING NOTES (not counted above)
1. Repeated fact. "G_c is inverted once and reused in all iterations" is stated in INTRODUCAO:31, bcd-calculo:82, inversao:10, requisitos-tempo:11, formato:109 and future-work:3. "275 inversions every T_c" is restated in requisitos-tempo:11 and arquiteturas-hardware:11 (twice). Items 38, 74 and 79 flag the worst cases.
2. Inflated vocabulary (skill 2.2 and Restrictions), mostly in Methodology and Results, while the recently revised passages use plain verbs:
   - "utilize/utilized/utilizing": simulacao:43, 62; setup-hardware:38; arquiteturas:167; formato:35; formatos:96, 150; hardware:22, 191
   - "employ/employs": simulacao:1, 30, 43; setup-hardware:38; arquiteturas:11, 223; condicoes:32; formato:6; hardware:155; setup_simulacao:29; dbp:21; simuladores:3, 6
   - "possess/possessing": setup-hardware:38 ("inherently possesses"); hardware:19
   - "exhibit": condicoes:34; formato:41; formatos:168
   - "feature(s)/featuring": setup_simulacao:8; formato:41; formatos:170; arquiteturas:167
   - "necessitate": formato:38
   - "own dedicated": arquiteturas:13, 169; hardware:19
   "use", "has" or "needs" would do in all of these.
3. Problems outside the style criteria, but worth fixing:
   - Portuguese sentences inside English chapters: FUNDAMENTACAO/amostras-tc.tex:8 ("Assim, só há amostras nos slots em que os UEs alvo transmitem o PUSCH.") and RESULTADOS/setup_simulacao.tex:10 ("Como em [cite], o sistema tem uma única célula, ...").
   - Typos and broken references: modelo-de-sistema:1 "Each EU" (should be UE); modelo-de-sistema:42 "(Figure)" with no reference, and "BS combines" / "BS knows" without an article; dbp:15 "with ~[cite]:" left dangling; bcd-calculo:12 "the matrix K x K" (word order) and "The last DU reverses the sum" (should be "inverts").
   - Invisible zero-width characters (U+200B) in condicionamento.tex:4, 11, 18 and inversao.tex:4.
   - NOTA-SOBRE-IA.tex:10 uses "o artigo base"; your saved preferences say never to use that term. The chapter title is also in English while the body is in Portuguese.

MOST PROBLEMATIC SENTENCES
1. RESULTADOS/hardware.tex:82, "Resource usage follows the architecture, not the cycle limit." (G). The skill's own example case. The cycle limit is what selected each architecture, so the slogan hides the actual stepwise relation that the numbers right after it show.
2. FUNDAMENTACAO/rcc-local.tex:30, "The size of these results depends on the number of UEs K, and not on the number of antennas M." (G). Likely too absolute: the b_{c,i} terms are N vectors of size K, so the exchanged data also scales with N. This needs a technical check.
3. METODOLOGIA/simulacao.tex:64, "Consequently, the Symbol Error Rate (SER) is measured using the exact same inverse as that calculated by the hardware." (I). The connector turns a C-simulation match into a hardware claim.
4. INTRODUCAO.tex:40, "The accelerator uses Cholesky decomposition, which works with a non-diagonal noise covariance." (J). It repeats line 36 and attaches a reason that does not explain the choice; this is the first framing of the method a reader sees.
5. FUNDAMENTACAO/equalizacao.tex:27, "... suboptimal alternatives to the ML detector whose complexity is independent of the constellation scheme employed." (C). "whose" grammatically refers to the ML detector, so the sentence says the opposite of what is meant.
6. METODOLOGIA/formato.tex:41, "... making the result more dependent on the fractional part" (A). A causal claim that is central to choosing the integer and fractional bits is buried in a trailing participle, with no source.
7. RESULTADOS/hardware.tex:46 and :60 (P), together with the "As a result, the throughput is ... times" openings (I, items 104 to 108). The architecture subsections are lists of percentage ranges in identical frames, and the reader cannot tell which number supports which point.
8. RESULTADOS/formatos.tex:98, "Thus, the primary factor driving the divergence ... depends on the modulation scheme." (B). It is the conclusion of the format analysis, but its convoluted nominal subject hides the simple finding (format dominates with QPSK, decentralization with 16-QAM).
9. FUNDAMENTACAO/fpga.tex:70, "Many tools call the interval throughput." (E). Inside a run of short definitions, it seems to contradict the very next sentence; this definition underlies the whole timing analysis.
10. FUNDAMENTACAO/amostras-tc.tex:8, "The double-symbol DM-RS occupies 4 OFDM symbols ..." (J). It reformulates line 5 ("two consecutive OFDM symbols at each position") with a different number, and it sits in the paragraph that derives N, a key parameter.
```
