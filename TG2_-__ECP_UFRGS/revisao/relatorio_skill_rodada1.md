# Relatorio da skill academic-writing-review: rodada 1

2026-11-23, modo diagnostico, as cegas: subagente sem contexto, copia dos capitulos sem as marcas do orientador.
Skill ainda sem o criterio "X, not Y". Nao pegou nenhuma das duas frases marcadas pelo orientador como "frase de claude" (hardware.tex:82, latencia-vazao.tex:37).
Linhas = linhas dos .tex em 2026-11-23, antes das correcoes em verde.

```text
Style diagnosis using the academic-writing-review skill, diagnostic mode, of /tmp/claude-1000/-home-juliana-GitHub-TCC-TG2----ECP-UFRGS/1428e9bf-c043-47b2-8b42-7c0f7e0b91fc/scratchpad/texto/chapters/

I read every file in that directory, plus the skill's SKILL.md and references/stylistic-criteria.md, and nothing else. I edited and created no files.

Conventions:
- Labels are the skill's letters A–Q. One item, "Vocab (ref 5.4)", uses section 5.4 of the reference file (Formality and Vocabulary), which has no letter.
- Each item has one main criterion. Secondary ones appear only in the reason.
- Sentences are quoted as they appear in the source. I removed the \textcolor{GREEN}{...} wrappers and kept the text inside them. Other LaTeX is kept.
- A pattern that runs over several sentences (E, P) is flagged once, at its first sentence or most representative one.
- Chapter buckets: Introduction = INTRODUCAO; Background = FUNDAMENTACAO_TEORICA + FUNDAMENTACAO/*; Related Work = TRABALHOS_RELACIONADOS*; Methodology = METODOLOGIA*; Results = RESULTADOS*; Conclusions = CONCLUSAO.TEX + CONCLUSAO/*; AI Note = NOTA-SOBRE-IA (judged as written, in Portuguese).
- Most of the text is short and direct. I did not flag short definitional sentences or technical enumerations.

== 1. FLAGGED SENTENCES ==

-- Introduction --
1. INTRODUCAO.tex:5 | L | "The evolution toward fifth-generation (5G) and sixth-generation (6G) wireless systems demands ever-increasing spectral efficiency and data throughput." | Generic opener that says nothing specific to the work. The next sentence adds a nominalization ("drives the adoption of").
2. INTRODUCAO.tex:36 | Q | "None of them is in the context of BCD-MMSE (Chapter~\ref{chap:relatedwork})." | Split off from the previous sentence, which leaves an awkward fragment ("is in the context of"). The contrast reads better as one sentence.
3. INTRODUCAO.tex:42 | P | "First, a Python simulator selects the fixed-point format by the increase in Signal-to-Noise Ratio (SNR) relative to the 64-bit floating-point inversion, measured on the Symbol Error Rate (SER) curves." | Two acronym definitions, a comparison and a measurement method in one sentence. "Selects ... by the increase" is unclear.
4. INTRODUCAO.tex:42 | P | "Each architecture is sized to invert the $\mathbf G_c$ matrices of one DU, one per PRB, within the duration of the coherence block, before the next set of noise samples arrives." | Four stacked qualifiers. "Within the duration of the coherence block" and "before the next set ... arrives" say the same thing (also J).

-- Background --
5. FUNDAMENTACAO_TEORICA.tex:22 | J | "Equalization estimates the symbol vector $\mathbf s$ from the received signal $\mathbf y$ by combining the signals from all antennas." | Repeats modelo-de-sistema.tex:42, where equalization is already described twice ("combines the signals from all antennas"; "estimate the vector s from y").
6. FUNDAMENTACAO/modelo-de-sistema.tex:3 | P | "All UEs use the same time and frequency resources simultaneously, and the BS needs to separate the signal from each one, received by each antenna of the Base Station into its own RF chain." | Three ideas in one sentence. "Received by each antenna ... into its own RF chain" attaches ambiguously.
7. FUNDAMENTACAO/modelo-de-sistema.tex:42 | J | "The goal of equalization is to estimate the vector $\mathbf{s}$ from $\mathbf{y}$ minimizing the detection error." | Restates the opening of the same paragraph, and appears after the sentence on detection, which breaks the order.
8. FUNDAMENTACAO/multipercurso.tex:4 | P | "The result is large-scale fading when path loss and shadowing, caused by large obstacles such as buildings or hills, are also taken into account \cite{tse-viswanath}." | "The result" has no clear referent, the participial insertion splits the clause, and the logical relation between small- and large-scale fading is unclear.
9. FUNDAMENTACAO/multipercurso.tex:10 | A | "As a user moves, the received signal undergoes a Doppler shift, causing variations in the communication channel." | The trailing participle carries the main causal point. A finite verb would state it directly.
10. FUNDAMENTACAO/multipercurso.tex:10 | C | "The coherence time values in this work are determined using the $f_D$ values specified in the test conditions established by 3GPP \cite{3gpp-ts38104} for the FR1 and FR2 frequency ranges." | Chain of reduced relatives ("specified in", "established by", "for"). Long noun chain before the verb.
11. FUNDAMENTACAO/modelo-de-canal.tex:12 | B | "They do not account for the environment's geometry and, therefore, do not cover the analysis of the channel's temporal evolution resulting from UE movement." | "Cover the analysis of the ... evolution resulting from" stacks nominalizations. Something like "cannot model how the channel changes as the UE moves" is more direct.
12. FUNDAMENTACAO/modelo-de-canal.tex:13 | L | "These models strike a balance between the characteristics of stochastic and deterministic models." | Generic topic sentence. The next sentence carries the content.
13. FUNDAMENTACAO/modelo-de-canal.tex:13 | G | "A quasi-deterministic model defines a process governed by fixed laws, yet one that incorporates a degree of randomness through noise and/or variability." | Symmetrical "X, yet one that Y" contrast with vague terms ("fixed laws", "and/or variability").
14. FUNDAMENTACAO/simbolos.tex:6 | B | "Information bits undergo digital modulation to be transformed into a signal that can be transmitted over a channel." | "Undergo ... to be transformed" is a nominal/passive construction. It also restates line 2 ("Modulation defines how each group of bits is converted into a symbol") (J).
15. FUNDAMENTACAO/simbolos.tex:24 | C | "The Physical Resource Blocks (PRBs) are the RBs inside the part of the band configured for the transmission, which has from 1 to 275 RBs \cite{3gpp-ts38211, lin-lee-5g}." | "Which" could refer to "the band", "the part" or "the transmission".
16. FUNDAMENTACAO/dbp.tex:6 | P | "In DBP, the $M$ base-station antennas are partitioned into $C$ clusters with $M_c$ antennas, each cluster with a Distributed Unit (DU) with local radio-frequency circuitry and baseband processing fabric such as custom ASICs, FPGAs, or DSPs \cite{decentralized2017}." | Three chained "with" phrases plus a list. Better as two sentences (partition; what each DU contains).
17. FUNDAMENTACAO/covariancia.tex:4 | I | "Therefore, its covariance is an $M\times M$ matrix with non-zero off-diagonal entries." | The connector suggests an inference the previous sentence does not support: reaching all antennas gives the size, not the non-zero off-diagonal entries.
18. FUNDAMENTACAO/equalizacao.tex:27 | C | "Linear equalizers are linear filters and suboptimal alternatives to the ML detector whose complexity is independent of the constellation scheme employed." | "Whose" attaches to "the ML detector", which says the opposite of what is meant.
19. FUNDAMENTACAO/equalizacao.tex:47 | J | "Noise also passes through the filter, since it is not considered." | Repeats line 40 ("without considering noise"). The next sentence gives the actual consequence.
20. FUNDAMENTACAO/equalizacao.tex:73 | J | "Thus, the minimization considers the different realizations of these variables, and not just a specific observation." | Spells out what "expected value" already means. Also has a G-type "and not just" contrast.
21. FUNDAMENTACAO/equalizacao.tex:96 | B | "The LMMSE equalizer leads to a slight increase in computational complexity compared with ZF, as it additionally requires estimating the noise covariance matrix $\mathbf{R}_n$ to compute the filter." | "Leads to a slight increase in" can simply be "is slightly more complex than".
22. FUNDAMENTACAO/equalizacao.tex:102 | A | "The equalization matrix $\mathbf{W}$ is computed only once per coherence block and reused for each received symbol, reducing the average computational cost per symbol by a factor of $1/N_\text{coh}$, where $N_\text{coh}$ is the number of symbols in the block \cite{zhao2025jsac}." | Trailing participle plus a "where" clause after it. The "once per block, reused" idea comes back in bcd-calculo:82, inversao:10 and simulacao:43.
23. FUNDAMENTACAO/bcd.tex:3 | J | "The BCD-MMSE algorithm was proposed to adapt the LMMSE to the decentralized MIMO architecture, with the DUs connected in a daisy-chain \cite{zhao2025jsac}." | Repeats the previous sentence ("needs to be adapted to this architecture") almost word for word.
24. FUNDAMENTACAO/rcc-local.tex:15 | C | "where $\mathbf n^i\in\mathbb C^{M\times1}$ is the noise sample in the $i$-th pilot RE, reference REs that the UEs transmit to the BS to estimate the channel \cite{marzetta2016fundamentals}." | The plural appositive "reference REs that ..." does not match the singular "pilot RE". The pilot definition reads better as its own sentence.
25. FUNDAMENTACAO/amostras-tc.tex:2 | I | "Thus, the estimate $\hat{\mathbf R}_{cc}$ is unique per PRB within each coherence time." | Third connector in a four-sentence paragraph (Therefore ... Thus). Each sentence is presented as a deduction from the one before.
26. FUNDAMENTACAO/amostras-tc.tex:5 | B | "The double-symbol DM-RS occupies two consecutive OFDM symbols at each position within the slot and allows for the differentiation of up to 12 UEs \cite{3gpp-ts38211}." | "Allows for the differentiation of" can be "distinguishes up to 12 UEs". The same construction recurs in condicoes-teste:32.
27. FUNDAMENTACAO/amostras-tc.tex:8 | I | "Thus, each PRB has at most 4 $\times$ 12 = 48 DM-RS REs per slot." | Same paragraph already has "therefore" (and the untranslated "Assim"). The arithmetic needs no connector.
28. FUNDAMENTACAO/amostras-tc.tex:12 | K | "Therefore, the number of samples available for all symbols is 24." | Restates what the two previous sentences already establish (the worst case is 24; the rule takes the minimum).
29. FUNDAMENTACAO/inversao.tex:10 | J | "DU inverts $\mathbf G_c$ once and uses the inverse in all iterations (Section~\ref{subsec:bcd}) \cite{li-tradeofs}." | Same statement as bcd-calculo.tex:82 a few paragraphs earlier, which is already cross-referenced.
30. FUNDAMENTACAO/simuladores.tex:3 | P | "This model integrates a deterministic layout of the MIMO system, including the locations of base stations (BS) and user equipment (UE), antenna orientation, the angular dependence of transmitted or received radio wave intensity, and subcarrier frequencies, with a set of large-scale random parameters derived from statistical distributions based on channel measurements." | A four-item list sits between "integrates X" and "with Y", so the reader loses the main structure.

-- Related Work --
31. TRABALHOS_RELACIONADOS/cholesky.tex:17 | Q | "The three detectors are centralized~\cite{wang2021tlbdinsa,wang2023bdnsepa,gangarajaiah2017cholesky}." | A one-sentence paragraph that cuts off a contrast (centralized vs. this work's decentralized case). It fits better joined to the previous or next paragraph.

-- Methodology --
32. METODOLOGIA.tex:4 | L | "This chapter describes the tools used and the tests performed for this work." | Generic announcement. The next sentences already state what was done.
33. METODOLOGIA.tex:4 | D | "Based on this analysis, the fixed-point formats for the inversion module, implemented on an FPGA, are selected." | Front-loaded modifier, passive, and an inserted participle. The tense also switches from past ("was simulated") to present.
34. METODOLOGIA.tex:4 | N | "The chapter begins by presenting the simulation workflow (Section~\ref{sec:simulador}) and the hardware tools (Section~\ref{sec:setup-hardware})." | Starts a two-sentence roadmap. The next sentence ("It then covers ...") lists four more sections in one long sentence (also P). The chapter opens with three kinds of announcement in a row.
35. METODOLOGIA/simulacao.tex:5 | I | "Therefore, the simulation parameters follow that work, except where the text indicates otherwise." | "Therefore" presents a design choice as a logical consequence of the cited work being the first of its kind.
36. METODOLOGIA/simulacao.tex:30 | I | "Consequently, they are generated once for each combination of these values." | Sentence-initial "Consequently" occurs 10 times in Methodology and 7 in Results, and 0 times in Introduction, Background, Related Work and Conclusions. Here the link is already obvious.
37. METODOLOGIA/simulacao.tex:41 | P | "With QPSK, the grid starts at $-20$~dB, because at $-10$~dB several curves are already at $\mathrm{SER} \leq 10^{-2}$, the point used to compare the equalizers and the formats (Section~\ref{subsec:aumento-snr})." | Exception, reason, an appositive definition of the reference point, and a cross-reference in one sentence.
38. METODOLOGIA/simulacao.tex:43 | Q | "The equalizers are calculated based on this." | Short sentence whose "this" has no clear antecedent (the samples? the symbols? both?).
39. METODOLOGIA/simulacao.tex:43 | J | "The channel remains constant within the coherence block (Section~\ref{subsec:bloco-coerencia}); therefore, each equalizer is computed once and applied to all 480 symbols." | Repeats equalizacao.tex:102 and the definition of the coherence block.
40. METODOLOGIA/simulacao.tex:43 | B | "This estimate is always subjected to Ledoit-Wolf shrinkage (Section~\ref{subsubsec:condicionamento-R}) before being used, even in cases where the estimate is already invertible." | "Is subjected to ... before being used, even in cases where" is wordy, and the same Section is cited in the sentence before.
41. METODOLOGIA/simulacao.tex:45 | J | "Consequently, no DU requires access to the samples from any other DU." | Spells out an obvious consequence of the previous sentence ("using only the samples from its $M_c$ antennas").
42. METODOLOGIA/simulacao.tex:62 | B | "This code is compiled using \texttt{g++} along with the \texttt{ap\_fixed} header files from Vitis HLS 2026.1, with a separate compilation performed for each combination of format $\langle W, I\rangle$, quantization mode, overflow mode (Table~\ref{tab:modos-apfixed}), and size $M_c$." | "With a separate compilation performed for" is a nominal tail. Simpler: "and is compiled separately for each ...".
43. METODOLOGIA/simulacao.tex:64 | I | "Consequently, the Symbol Error Rate (SER) is measured using the exact same inverse as that calculated by the hardware." | Another "Consequently". It also redefines SER, which was defined long before, and "exact same ... as that calculated" is redundant.
44. METODOLOGIA/condicoes-teste.tex:32 | B | "This work employs a double-symbol DM-RS, located at symbols 2, 3, 10, and 11 of each slot \cite[Tab.~6.4.1.1.3-4]{3gpp-ts38211}, as it enables the differentiation of DM-RS signals among $K = 8$ or 12 UEs (Section~\ref{subsubsec:disponibilidade-amostras})." | "Employs" and "enables the differentiation of". "Uses ... because it distinguishes" is more direct.
45. METODOLOGIA/condicoes-teste.tex:34 | I | "Consequently, they exhibit identical SER curves, and the simulations cover 5 distinct test conditions." | Connector repetition. It also joins two different consequences in one sentence.
46. METODOLOGIA/condicoes-teste.tex:36 | C | "This condition is TDLA30-75 in the low-mobility profile and TDLB100-400 in the high-mobility profile, which also has the smallest $N$." | "Which" could refer to the profile or to TDLB100-400.
47. METODOLOGIA/requisitos-tempo.tex:11 | J | "This results in $N_{\text{PRB}}$ inversions per DU every $T_c$ with $N_{\text{PRB}}$ PRBs." | Restates the previous sentence ("one inversion ... per PRB every $T_c$").
48. METODOLOGIA/requisitos-tempo.tex:43 | J | "The delay encompasses both the time spent waiting for samples and the latency of each inversion (i.e., the time elapsed from the start to the completion of an inversion)." | Redefines latency, which fpga.tex:70 already defines. "Encompasses" is also inflated.
49. METODOLOGIA/configuracoes.tex:1 | E | "Table~\ref{tab:paineis} presents these configurations." | Two short sentences in a row end with "these configurations" ("These configurations were adapted from ... Table presents these configurations"). They can be merged.
50. METODOLOGIA/setup-hardware.tex:20 | D | "Two sizes for $\mathbf{G}_c$, corresponding to the configurations described in Section~\ref{subsec:configuracoes-bs}, have been implemented: $16 \times 16$ and $32 \times 32$." | A participial insertion separates subject and verb. Direct order is clearer ("The module was implemented in two sizes, 16x16 and 32x32, ...").
51. METODOLOGIA/setup-hardware.tex:38 | J | "Complex multiplication and division operations are explicitly implemented in the code, with a specific type defined for each intermediate value; thus, the bit-width of every intermediate value is explicitly set within the code." | The clause after "thus" repeats the "with" clause before it.
52. METODOLOGIA/setup-hardware.tex:38 | Vocab (ref 5.4) | "The result of an operation with \texttt{ap\_fixed} types inherently possesses a sufficient number of bits; overflow only occurs when this result is assigned to a type with a smaller bit-width \cite[p.~74]{kastner-hls}." | "Inherently possesses a sufficient number of" is inflated wording for "has enough bits". The same register shows up in "utilize" (16 times in Methodology and Results) and "employ" (14).
53. METODOLOGIA/setup-hardware.tex:38 | A | "Consequently, intermediate values employ types with greater bit-widths than the $\langle W, I\rangle$ format (Table~\ref{tab:tipos-intermediarios}), with the result reverting to the specified format only at the output of each step." | Trailing "with ... reverting" absolute construction. Third "Consequently/thus" in the paragraph.
54. METODOLOGIA/setup-hardware.tex:38 | B | "Square root calculations are performed using the \texttt{hls::sqrt} function from Vitis HLS, operating directly within the defined format." | "Calculations are performed using" is a nominalization. The trailing participle is ambiguous: does the function operate, or the calculation?
55. METODOLOGIA/formato.tex:4 | C | "This increase corresponds to the horizontal distance between the two SER curves, which is the standard method for comparing two schemes \cite[p.~55]{tse-viswanath}." | "Which" refers to "distance", but a distance is not a method. It also repeats deteccao.tex:3 (J).
56. METODOLOGIA/formato.tex:11 | B | "The first stage involved varying the integer and fractional parts separately, while keeping the other part fixed (Table~\ref{tab:varredura-inicial})." | "Involved varying" can be "varied". The "while" clause is redundant with "separately".
57. METODOLOGIA/formato.tex:38 | B | "The selection process relied on the $\mathbf{G}_c$ matrices at two SNR points surrounding the operating point (defined as $\mathrm{SER} = 10^{-2}$ in floating-point arithmetic)." | "The selection process relied on" can be "the selection used".
58. METODOLOGIA/formato.tex:41 | A | "The matrix approaches a singular state when the smallest eigenvalue is very small, making the result more dependent on the fractional part (Section~\ref{subsubsec:ponto-fixo})." | The trailing participle carries the key point for format selection. It deserves a main clause.
59. METODOLOGIA/formato.tex:72 | P | "The integer and fractional parts with the lowest occupancy were chosen in each configuration and test condition, with an SNR increase of up to 3 dB and of up to 0.1 dB, in 1 and in 4 iterations." | Three crossed dimensions are added as trailing phrases, so the selection rule is hard to follow.
60. METODOLOGIA/formato.tex:107 | Q | "This can change the most used resource and the best mode." | The short sentence with a vague "This" separates the premise from the consequence ("Therefore, the 10 formats were simulated again").
61. METODOLOGIA/formato.tex:111 | Q | "The circuit has only one mode." | Starts a run of three short sentences in which the premise ("All configurations in a group use the same circuit") comes after the conclusion that depends on it.
62. METODOLOGIA/formato.tex:127 | P | "When selecting the mode, the fixed-point simulation did not use the entire SNR grid, only the SNR values around the operating point, where the floating-point BCD-MMSE reaches $\mathrm{SER} = 10^{-2}$: from the grid SNR just below this point up to 4--7~dB above it." | Front-loaded clause, a correction, a relative definition and a colon-range all in one sentence.
63. METODOLOGIA/formato.tex:127 | P | "With these results, the smallest format with all pairs within 3~dB and the smallest with all within 0.1~dB were chosen in each group, also with only the configurations with an IoTh of 10~dB (Section~\ref{sec:resultados-formato})." | Elliptical double subject plus the tacked-on "also with only ...". The second selection reads like an afterthought.
64. METODOLOGIA/arquiteturas-hardware.tex:5 | P | "A specific architecture was developed for every case to meet the cycle limits of each test condition, only in $16 \times 16$, with Vitis HLS directives that reduce the interval between inversions." | Purpose, scope restriction and means are stacked as trailing phrases. "Only in 16x16" is also repeated in the next paragraph.
65. METODOLOGIA/arquiteturas-hardware.tex:86 | A | "The \texttt{\#pragma HLS dataflow} directive, applied to the top-level function, implements a task-level pipeline across the four steps, with each step assigned to a specific matrix (Section~\ref{subsubsec:pipeline-tarefas})." | One of a recurring "with each X -ing/-ed" tail. Others: setup-hardware:22, here, :167, :169; hardware.tex:19, :27, :42. This one also has a participial insertion after the subject.
66. METODOLOGIA/arquiteturas-hardware.tex:167 | A | "Within the 151 and 113-cycle limits, the steps also form a dataflow, with each copy featuring its own divider." | Same "with each X -ing" tail, with the inflated verb "featuring". The divider detail is the new information and should be the main clause.
67. METODOLOGIA/arquiteturas-hardware.tex:167 | C | "LU decomposition, forward substitution, and inversion utilize systolic arrays: the $k$-loop, which iterates over a row or a summation, is nested within a pipelined loop, which HLS unrolls into $M_c = 16$ processing elements (PEs) (Section~\ref{subsubsec:arranjo-sistolico})." | Two nested "which" clauses after a colon. The second "which" is wrong: it is the inner k-loop that HLS unrolls, not the pipelined loop.
68. METODOLOGIA/arquiteturas-hardware.tex:169 | A | "In forward substitution and inversion, each PE adds a term and passes the partial sum to the next PE, following the same sequence as the unoptimized version, with each cycle computing a complete sum." | Two trailing modifiers (participle + "with" absolute). In the next sentence, "its own dedicated register" is redundant.
69. METODOLOGIA/arquiteturas-hardware.tex:171 | C | "The required row might still be within the pipeline during the final iterations of the LU decomposition and the initial iterations of the forward substitution, which are relatively short." | It is unclear whether "which" refers to both sets of iterations or only the last.
70. METODOLOGIA/arquiteturas-hardware.tex:208 | P | "A sample was saved in each condition: some matrices randomly selected by configuration and SNR point, and the most extreme in range and precision, such as those with the largest element and the largest condition number." | Two sampling criteria and examples after a colon. Hard to tell what "the most extreme in range and precision" means.
71. METODOLOGIA/arquiteturas-hardware.tex:221 | P | "Power was estimated from the switching activity of the routed design (Section~\ref{subsec:potencia}): the version without optimizations under the 5 test conditions, and each optimized architecture only under its own." | The elliptical list after the colon ("under its own") makes the reader reconstruct the missing verb and noun.

-- Results --
72. RESULTADOS/setup_simulacao.tex:19 | J | "The Python simulator reads the stored channels and runs the rest of the simulation flow." | Near-copy of line 2 ("The Python simulator reads the stored channels and sets the other parameters: ..."). The following sentence repeats the same four-group list.
73. RESULTADOS/setup_simulacao.tex:27 | A | "The power of the UEs was also adjusted via channel normalization, defined by the parameter \texttt{M2\_\allowbreak{}Channel.\allowbreak{}normalization}, ensuring that signals from UEs located at varying distances arrived at the BS with the same average power." | Participial insertion plus a trailing "ensuring that" clause, which holds the actual purpose.
74. RESULTADOS/setup_simulacao.tex:29 | B | "This convention is governed by the parameter \texttt{M5\_\allowbreak{}Noise.\allowbreak{}beta\_\allowbreak{}convention} and follows the approach of averaging interference at each antenna, a method also employed in \cite{tomasin-interference}." | "Is governed by", "follows the approach of averaging" and "a method also employed in" are three nominal or inflated phrases for a simple fact.
75. RESULTADOS/formatos.tex:5 | N | "For each group, the section presents the effect of the format on the SNR increase, the chosen formats, and how much of the increase over LMMSE comes from decentralization and how much from the format." | Starts a four-sentence roadmap ("Then, Section ... shows", "Section ... then shows", "... are presented by ..."), right after the signposting sentence at :3.
76. RESULTADOS/formatos.tex:37 | A | "In contrast, this increase is significantly larger with QPSK, reaching 2.6~dB for the $\langle 18,8\rangle$ format, which exceeds the increase due to decentralization." | Participle plus "which" tail. The key comparison (format effect larger than decentralization effect) is buried at the end.
77. RESULTADOS/formatos.tex:37 | K | "Thus, QPSK appears to be more sensitive to the approximations introduced by the numerical format than 16-QAM." | Restates the two previous sentences as a paragraph conclusion. "Appears" is a hedge the data does not call for (M).
78. RESULTADOS/formatos.tex:62 | Q | "This goes up to $\langle 28,12\rangle$ in 2G and 2H, while 1G and 1H remain below 3 dB from $\langle 24,12\rangle$." | Vague "This" with no clear subject. Split from the previous sentence it depends on.
79. RESULTADOS/formatos.tex:64 | Q | "These formats only gain fractional bits." | A run of four short sentences (increase hardly changes / only fractional bits / decreases at <28,14> / Therefore more integer bits) breaks one causal argument into pieces.
80. RESULTADOS/formatos.tex:64 | P | "A likely explanation is the SNR at which the group operates." | Opens a seven-sentence causal chain (more antennas, lower SNR, fixed E_s, sigma^2, interference, R_cc, G_c, IoTh). The link back to "more integer bits" is never stated, so the reader has to rebuild it.
81. RESULTADOS/formatos.tex:64 | A | "Consequently, the combined noise and interference become stronger as the SNR decreases, causing $\hat{\mathbf R}_{cc}$ to increase as well." | The trailing "causing" hides the next link in the causal chain.
82. RESULTADOS/formatos.tex:64 | A | "An IoTh of 20 dB results in ten times more noise-plus-interference than an IoTh of 10 dB at the same SNR, leading to even larger values for these elements." | Same trailing-consequence pattern in the same paragraph. "Results in ... leading to" is a double consequence.
83. RESULTADOS/formatos.tex:66 | J | "That is, the BCD-MMSE gets closer to the LMMSE with more antennas, as also happens in \cite{zhao2025jsac}." | Rephrases the previous sentence. "As also happens in \cite" occurs three times in this file (:64, :66, :96).
84. RESULTADOS/formatos.tex:90 | E | "Consequently, each cluster contains 16 antennas, just as in group 1." | The group paragraphs open with the same template ("Group N has ... antennas as group M ... Thus/Consequently, each cluster has ...", compare :62). Connector plus arithmetic each time.
85. RESULTADOS/formatos.tex:96 | A | "In Figure~\ref{fig:descentralizacao-grupo3}, decentralization yields a greater increase in SNR compared to group 2, bringing it closer to the levels seen in group 1." | In the trailing participle, "it" is ambiguous (the increase? group 3?).
86. RESULTADOS/formatos.tex:96 | E | "The BCD-MMSE moves further from the LMMSE with more clusters, as also happens in \cite{zhao2025jsac}." | Third use of the same comparison formula ("as also happens in"). A predictable closing tag.
87. RESULTADOS/formatos.tex:98 | B | "Thus, the primary factor driving the divergence between BCD-MMSE and LMMSE across the three groups depends on the modulation scheme." | Long nominal subject. The logic is also confused: a "factor" that "depends on" something. The meaning is "which factor dominates depends on the modulation".
88. RESULTADOS/formatos.tex:98 | P | "With QPSK, the numerical format carries as much weight as the decentralization, or even more, in one 3~dB format of each group: $\langle 18,8\rangle$ (IoTh of 10~dB) in group 1, $\langle 22,12\rangle$ (IoTh of 10~dB) in group 2, and $\langle 24,12\rangle$ (all configurations) in group 3." | Comparison, a correction ("or even more"), a scope limit and a three-part list with parentheticals in one sentence.
89. RESULTADOS/formatos.tex:129 | A | "Excluding the 20~dB IoTh configurations results in formats that are 2 to 6 bits smaller, with the 0.1~dB format becoming $\langle 24,12\rangle$ in all three groups." | A gerund subject and a trailing "with ... becoming". The second fact deserves its own clause.
90. RESULTADOS/formatos.tex:150 | P | "Each row of plots represents a group of configurations, while each column corresponds to a criterion from Table~\ref{tab:formatos-escolhidos}; the BCD-MMSE in each plot utilizes the format selected for that specific case." | Three layout rules joined by "while" and ";". "Utilizes ... that specific case" is inflated.
91. RESULTADOS/formatos.tex:166 | A | "In group 3, the $\langle 30,14\rangle$ format has two more integer bits than the $\langle 24,12\rangle$ format, causing the plateau to end earlier." | The causal result is again a trailing participle. The paragraph's first sentence already states the rule (also J).
92. RESULTADOS/formatos.tex:168 | I | "However, the groups with smaller clusters (groups 1 and 3) exhibit the greatest gap between the BCD-MMSE curves for IoTh values of 10~dB and 20~dB, particularly when using 16-QAM (Figures~\ref{fig:descentralizacao-grupo1} and \ref{fig:descentralizacao-grupo3})." | "However" signals a contrast that is not there. The two preceding short sentences ("The LMMSE ... is in floating point. So ...") also break up the logic (Q).
93. RESULTADOS/formatos.tex:172 | C | "16-QAM operates at higher SNRs, where such overflows occur less frequently, although the modulation scheme itself does not alter $\mathbf G_c$ (Section~\ref{subsec:hw-matrizes})." | "Where" plus "although" stacked at the end. The concession matters (G_c does not depend on the modulation) but sits at the very end.
94. RESULTADOS/hardware.tex:10 | N | "Section~\ref{subsec:resultados-recursos-arquitetura} analyzes the resources of each architecture, in the same order as Section~\ref{subsec:hw-arquiteturas}." | Starts a run of four "Section X shows/compares/analyzes" sentences right after the announcement at :8. Uniform roadmap (also E).
95. RESULTADOS/hardware.tex:13 | N | "In the following sections, each architecture is compared with the version without optimization, in the same format." | A second roadmap three lines after the first, followed by two sentences on where the appendix values are.
96. RESULTADOS/hardware.tex:19 | A | "In the TDLA30-5 architecture, the four dividers for LU decomposition and forward substitution are pipelined, with each stage possessing its own dedicated hardware." | "With each X -ing" tail. "Possessing its own dedicated" is inflated and redundant.
97. RESULTADOS/hardware.tex:21 | E | "As a result, the throughput of TDLA30-5 is 3.6 to 4.5 times that of the unoptimized version." | All four architecture subsections open their results paragraph with the same template ("As a result," :21, :34, :60; "Consequently," :46; then "the throughput ... is X to Y times that of the unoptimized version"), followed by the same "usage increases from a% to b% (c times)" sequence.
98. RESULTADOS/hardware.tex:27 | A | "In the TDLA30-5, the steps operate one at a time, with each intermediate matrix residing in a single memory." | Same "with each X -ing" tail, with an inflated verb ("residing").
99. RESULTADOS/hardware.tex:46 | P | "For the TDLA30-75, DSP utilization increases from 1.4–3.1\% to 6.3–13.5\% (4.0 to 4.5 times); LUT utilization rises from 0.5–1.0\% to 3.7–9.0\% (7.1 to 9.1 times); and BRAM utilization grows from 0.3–0.5\% to 3.6–6.7\% (10.7 to 16.4 times)." | Nine numeric ranges in one sentence. The verbs rotate ("increases/rises/grows") only to avoid repetition, which the skill advises against. Most of this belongs in the appendix table.
100. RESULTADOS/hardware.tex:60 | P | "In the TDLB100-400, the DSPs reach 57.1 to 72.4\% (36.2 to 41.0 times), the LUTs, 27.6 to 51.0\% (56.4 to 63.3 times), and the BRAMs, 10.0 to 20.2\% (29.8 to 49.5 times), without the $\langle 30,14\rangle$, which does not fit in the FPGA." | Gapped list of six ranges plus a trailing exclusion and a "which" clause. The preceding sentence has the same density.
101. RESULTADOS/hardware.tex:191 | J | "Energy is defined as the dynamic power multiplied by the time required for an inversion (Section~\ref{subsec:hw-potencia})." | Repeats the definition from arquiteturas-hardware.tex:223, which the sentence itself cross-references.
102. RESULTADOS/hardware.tex:191 | A | "In TDLA30-10, resource utilization remains nearly unchanged relative to TDLA30-5 (Section~\ref{subsec:resultados-recursos}); however, the dataflow reduces the time per inversion, causing the energy to drop by half." | The main result (energy halves) is a trailing participle.
103. RESULTADOS/hardware.tex:191 | J | "The unoptimized version for the $32 \times 32$ case utilizes approximately the same amount of resources as the $16 \times 16$ version; however, the time per inversion is longer, leading to an energy consumption approximately 6 times greater than that of the $16 \times 16$ version." | The first half repeats hardware.tex:84. The ending is a "leading to" plus nominalization ("an energy consumption ... greater").
104. RESULTADOS/hardware.tex:209 | K | "Thus, the dynamic power follows the parallelism of the architecture, and the energy per inversion among the optimized architectures is higher in those with less parallelism (TDLA30-5 and TDLA30-10)." | Closing summary that restates :155 and :191 and is repeated again in conclusao.tex:11.
105. RESULTADOS/compromisso.tex:69 | N | "This section concludes the analysis of formats and hardware with the trade-off between the SNR increase, power, and energy." | Announcement that repeats the section title. The second sentence (UE energy cost) is the real opener.

-- Conclusions --
106. CONCLUSAO/conclusao.tex:7 | P | "The format depends on the group and on the SNR increase limit: at the 3~dB limit, clusters of 32 antennas (group 2) need more integer bits than clusters of 16, and the 0.1~dB limit requires larger formats in all groups (Table~\ref{tab:formatos-escolhidos})." | Two findings with different scopes are joined after a colon. The second ("larger formats in all groups") does not explain the first.
107. CONCLUSAO/conclusao.tex:17 | P | "Counting only collection and inversion, without the other BS tasks, only the two conditions with the shortest coherence time, which use systolic arrays, stay below the 1~ms latency expected by the ITU-R (Section~\ref{sec:resultados-atraso})." | Front-loaded double qualification, a repeated "only", and an inserted relative clause before the verb.
108. CONCLUSAO/future-work.tex:3 | C | "Further extensions are to implement in hardware the other BCD-MMSE inversions, which are currently computed in floating point, and to evaluate the SER with more than one iteration of the algorithm, which does not change the number of inversions of $\mathbf G_c$." | Two parallel infinitives, each followed by a "which" clause. The verb-object order is also inverted ("implement in hardware the other ...").

-- AI Note (Portuguese) --
109. NOTA-SOBRE-IA.tex:8 | P | "O assistente ajudou a resumir as referências, a escrever e depurar o simulador e os scripts dos testes em ponto fixo, o código HLS e os scripts de síntese, implementação e potência." | Ambiguous coordination: it is unclear whether "o código HLS" and "os scripts de síntese" depend on "escrever e depurar". Better as two sentences. The rest of the note is direct and needs no change.

== 2. TOTALS ==

Total flagged sentences: 109

Per criterion:
- P Information overload: 21
- A Participial/gerund tails: 17
- J Redundant explanations: 15
- B Nominalization: 12
- C Subordination/ambiguous relatives: 10
- I Connectors: 8
- Q Fragmentation: 7
- N Signposting: 5
- E Syntactic uniformity: 4
- K Redundant concluding sentence: 3
- L Generic introduction: 3
- D Front-loading/inversion: 2
- G Symmetrical contrast: 1
- Vocab (ref. file 5.4): 1
- F, H, M, O: 0. There are no em dashes. Hedging is rare and mostly legitimate. Sentence lengths vary.
- Sum: 109

Per chapter:
- Introduction: 4
- Background: 26
- Related Work: 1
- Methodology: 40
- Results: 34
- Conclusions: 3
- AI Note: 1
- Sum: 109

Pattern-level findings (connector counts are sentence-initial, not counting LaTeX comment lines; "utilize/employ" counts all occurrences):
- "Consequently,": Methodology 10, Results 7, all other chapters 0.
- "As a result,": Results 4 only, three of them opening the hardware results paragraphs.
- "Thus,": Background 7, Methodology 4, Results 7, Conclusions 2.
- "Therefore,": Background 7, Methodology 5, Results 5.
- "utiliz-": Methodology 5, Results 10, Related Work 1.
- "employ": Background 4, Methodology 8, Results 2.
- "as also happens in \cite": 3, all in formatos.tex.
- The trailing "with each X -ing/-ed" construction appears at least 7 times in the hardware text.
- Introduction, Related Work and Conclusions are mostly short and direct. Methodology and Results carry most of the inflated vocabulary, connector chains and trailing participles. They read like a different register.

== 3. MOST PROBLEMATIC (ranked by impact on comprehension) ==

1. RESULTADOS/formatos.tex:64 (items 79-82), "A likely explanation is the SNR at which the group operates." and the chain after it. This is the main explanation of why group 2 needs more integer bits. It is broken into fragments, then a seven-step chain of short claims and trailing participles, and it never returns to "integer bits". The reader has to rebuild the argument.
2. RESULTADOS/formatos.tex:98 (item 87), "Thus, the primary factor driving the divergence ... depends on the modulation scheme." This is the conclusion of the format analysis, and it is both nominal and logically off: a factor does not "depend". The next sentence (item 88) packs the evidence into a dense list.
3. RESULTADOS/hardware.tex:46 and :60 (items 99, 100), together with the template at item 97. Four subsections repeat the same "As a result/Consequently, throughput is X times ... usage increases from a% to b% (c times)" block, with up to nine numeric ranges per sentence and rotating verbs. The text reads like a table, and the main trend (resources follow architecture) gets lost.
4. METODOLOGIA/arquiteturas-hardware.tex:167 (item 67), the nested "which ... which" sentence. It is technically confusing, and the second relative clause names the wrong loop as the one HLS unrolls.
5. METODOLOGIA/simulacao.tex:41/43 (items 37-40). The core simulation description mixes an exception with its reason and an inline definition, uses a vague "based on this", repeats the coherence-block reuse, and cites the same Section twice in a row.
6. INTRODUCAO.tex:42 (items 3, 4). The one paragraph that states the method has an unclear "selects ... by the increase" and a sentence with four stacked timing qualifiers, two of them redundant.
7. FUNDAMENTACAO/equalizacao.tex:27 (item 18). The relative clause attaches to "the ML detector" and makes the sentence say the opposite of what is meant: the linear equalizers' complexity is the one that does not depend on the constellation.
8. FUNDAMENTACAO/simuladores.tex:3 (item 30). A four-item list sits between "integrates" and "with", so the main structure of the sentence is lost.
9. METODOLOGIA.tex:4 (items 32-34) and RESULTADOS/hardware.tex:10/13 (items 94, 95). Chapter and section openings stack generic announcements and roadmaps (one runs to four sentences) before any content. formatos.tex:5 (item 75) does the same.
10. FUNDAMENTACAO/modelo-de-sistema.tex:3 (item 6). The first description of the massive MIMO uplink ends with an ambiguous participial clause ("received by each antenna ... into its own RF chain").

== 4. OUTSIDE THE STYLE CRITERIA (not counted in the totals) ==

These came up while reading and are worth fixing:
- Portuguese left in English chapters:
  - FUNDAMENTACAO/amostras-tc.tex:8 "Assim, só há amostras nos slots em que os UEs alvo transmitem o PUSCH."
  - RESULTADOS/setup_simulacao.tex:10 "Como em \cite{zhao2025jsac}, o sistema tem uma única célula, e os $r$ UEs interferentes são sorteados na mesma área que os UEs alvo."
- Visible defects:
  - FUNDAMENTACAO/modelo-de-sistema.tex:1 "Each EU is served" (should be UE).
  - modelo-de-sistema.tex:42 "This step is equalization (Figure)." has no reference.
  - The same line says "BS combines" and "when BS knows", without the article.
  - FUNDAMENTACAO/bcd-calculo.tex:12 "The last DU reverses the sum": "reverses" probably should be "inverts", and the wording changes the meaning.
  - FUNDAMENTACAO/dbp.tex:15 "with ~\cite": stray space before ~.
  - dbp.tex:8 "for a $C$ cluster" (should be "for cluster $c$").
  - dbp.tex:6 has a plain "vector s" with no math markup.
  - FUNDAMENTACAO/inversao.tex:10 "DU inverts" lacks an article.
- Invisible zero-width characters: FUNDAMENTACAO/condicionamento.tex:4, :11, :18 and FUNDAMENTACAO/inversao.tex:4 ("singular values ​​of", "is ​​the", "eigenvalues ​​\cite").
- INTRODUCAO.tex:42 writes "0.1dB" and "3dB" without the "~" spacing used elsewhere.
- Missing inputs: FUNDAMENTACAO/fig-prb-dmrs.tex and FUNDAMENTACAO/fig-dmrs-n.tex are \input from amostras-tc.tex but are not in the directory, so their captions were not checked.
```
