\newpage

# Appendix A: Worked Examples {-}

The examples below illustrate the definitions of Section 4. They are not instances of the reference cases and no instance of the frozen protocol is revealed.

## A.1 One qubit, $Z$ data only

With $\rho = \tfrac12(I + xX + yY + zZ)$, positivity is equivalent to $x^2 + y^2 + z^2 \le 1$. The evidence $\langle Z\rangle = z_0$ fixes $z = z_0$, so
$$\mathcal{C} = \{(x, y, z_0) : x^2 + y^2 \le 1 - z_0^2\}.$$
This set is a single point if and only if $|z_0| = 1$. For $|z_0| < 1$ the state is non-identifiable. The property $\langle Z\rangle$ equals $z_0$ on $\mathcal{C}$ and is identifiable. The property $\langle X\rangle = x$ has identification interval $[-\sqrt{1 - z_0^2},\, +\sqrt{1 - z_0^2}]$, so it is non-identifiable unless $|z_0| = 1$. This reproduces the content of Figure 2.

## A.2 Two qubits, computational-basis probabilities only

Let the evidence be the four probabilities $p_{00}, p_{01}, p_{10}, p_{11}$ of the outcomes of $Z$ measurements on both qubits, with $\sum p_{ij} = 1$. A density matrix in the computational basis has diagonal $(p_{00}, p_{01}, p_{10}, p_{11})$ for every compatible state, while its off-diagonal entries are free subject to positivity. The state is therefore non-identifiable whenever at least two of the $p_{ij}$ are positive.

The property $\langle Z\otimes Z\rangle = p_{00} - p_{01} - p_{10} + p_{11}$ depends only on the diagonal, so it is identifiable. This is an instance of the situation of Proposition 2: the state is not identifiable, while the property is. In the extreme example $p_{00} = p_{11} = \tfrac12$ the property equals $1$ on every compatible state, although the compatible set contains both the classical mixture and the Bell state $(|00\rangle + |11\rangle)/\sqrt2$ and every state in between.

The property $\langle X\otimes X\rangle = 2\,\mathrm{Re}(\rho_{00,11} + \rho_{01,10})$ is, in contrast, non-identifiable. Positivity requires $|\rho_{00,11}| \le \sqrt{p_{00}p_{11}}$ and $|\rho_{01,10}| \le \sqrt{p_{01}p_{10}}$, and both bounds can be attained simultaneously, because setting only these two off-diagonal pairs non-zero gives a block-diagonal matrix that is positive semidefinite if and only if the two bounds hold. The identification interval is therefore
$$\big[-2(\sqrt{p_{00}p_{11}} + \sqrt{p_{01}p_{10}}),\ +2(\sqrt{p_{00}p_{11}} + \sqrt{p_{01}p_{10}})\big],$$
which has positive width unless the products vanish. For $p_{ij} = \tfrac14$ the interval is $[-1, 1]$, the full range of the observable.

## A.3 A statistical identification interval, symbolically

For a single qubit with the three bases $X$, $Y$, $Z$ and Clopper--Pearson intervals $[L_b, U_b]$ for $p_b = (1 + r_b)/2$, where $r_b$ is the corresponding Bloch component, the statistically compatible set is the intersection of the unit ball with the box $r_b \in [2L_b - 1, 2U_b - 1]$. The statistical identification interval of the property $\langle X\rangle$ is contained in the first side of the box, so its width is at most $2(U_X - L_X)$. It can be smaller if the ball cuts the box. If the three intervals are such that the box does not meet the ball, the statistical set is empty, which is the event bounded by Proposition 4.

# Appendix B: Proofs of the Propositions {-}

**Proof of Proposition 1.** The feasible set of each program is $\mathcal{C}(p)$, defined by the semidefinite constraint $\rho \succeq 0$ and linear equality constraints. The objective $\mathrm{Tr}(\rho O)$ is linear. Hence both problems are semidefinite programs (Vandenberghe & Boyd, 1996). The feasible set is compact, so the optimal values exist and equal $f_{\min}$ and $f_{\max}$. By Definition 4, the property is identifiable if and only if they coincide. $\square$

**Proof of Proposition 2.** If the state is identifiable, $\mathcal{C}(p)$ is a singleton, and any function of the state is constant on it. For the converse, Appendix A.2 gives a counterexample: with $p_{00} = p_{11} = \tfrac12$ the set $\mathcal{C}(p)$ contains more than one state, while $\langle Z\otimes Z\rangle = 1$ on all of it. $\square$

**Proof of Proposition 3.** Let $p_{b,o} = \mathrm{Tr}(\rho_0 E_{b,o})$ for some state $\rho_0$. Then $\rho_0$ satisfies all constraints that define $\mathcal{C}(p)$, so $\rho_0 \in \mathcal{C}(p)$. $\square$

**Proof of Proposition 4.** For each basis $b$, the Clopper--Pearson interval satisfies $\mathbb{P}(p_b \notin [L_b, U_b]) \le \alpha_b$ for every value of $p_b$ (Clopper & Pearson, 1934; Brown et al., 2001). The event $\{\rho^\ast \notin \mathcal{C}_{\mathrm{stat}}\}$ is contained in the union over $b$ of the events $\{p_b \notin [L_b, U_b]\}$, because $\rho^\ast$ satisfies $\mathrm{Tr}(\rho^\ast E_{b,+}) = p_b$ and is a state. By the union bound,
$$\mathbb{P}(\rho^\ast \notin \mathcal{C}_{\mathrm{stat}}) \le \sum_{b=1}^{3} \alpha_b = 3\alpha_b = \alpha .$$
The union bound requires no independence between the intervals. If $\rho^\ast \in \mathcal{C}_{\mathrm{stat}}$, then $\mathcal{C}_{\mathrm{stat}}$ is non-empty and $\mathrm{Tr}(\rho^\ast O)$ lies in $I^{\mathrm{stat}}_O$. Hence $\mathbb{P}(\mathcal{C}_{\mathrm{stat}} = \emptyset) \le \mathbb{P}(\rho^\ast \notin \mathcal{C}_{\mathrm{stat}}) \le \alpha$ and $\mathbb{P}(\mathrm{Tr}(\rho^\ast O) \in I^{\mathrm{stat}}_O) \ge 1 - \alpha$. $\square$

# Appendix C: Semidefinite Programs {-}

**Structural reference.** For ideal evidence $p$ and an observable $O$:

| Program | Objective | Constraints |
|---|---|---|
| $\mathrm{SDP}_{\min}$ | minimise $\mathrm{Tr}(\rho O)$ | $\rho \succeq 0$, $\mathrm{Tr}\,\rho = 1$, $\mathrm{Tr}(\rho E_{b,o}) = p_{b,o}$ for all $b, o$ |
| $\mathrm{SDP}_{\max}$ | maximise $\mathrm{Tr}(\rho O)$ | the same |

**Statistical reference.** For Clopper--Pearson intervals $[L_b, U_b]$:

| Program | Objective | Constraints |
|---|---|---|
| $\mathrm{SDP}^{\mathrm{stat}}_{\min}$ | minimise $\mathrm{Tr}(\rho O)$ | $\rho \succeq 0$, $\mathrm{Tr}\,\rho = 1$, $L_b \le \mathrm{Tr}(\rho E_{b,+}) \le U_b$ for all $b$ |
| $\mathrm{SDP}^{\mathrm{stat}}_{\max}$ | maximise $\mathrm{Tr}(\rho O)$ | the same |

The decision that a property is identifiable is made when $f_{\max} - f_{\min} \le \tau$ for a numerical tolerance $\tau$ that is part of the protocol. A statistical set is declared empty when the corresponding feasibility problem is certified infeasible. When a solver returns neither a certificate of optimality nor of infeasibility, the outcome is recorded as NUMERICAL_FAILURE.

# Appendix D: Parameter Summary {-}

**Table S1.** Pre-registered quantities and design counts.

| Item | Value |
|---|---|
| Overall level $\alpha$ | 0.05 |
| Per-basis level $\alpha_b$ | 0.01667 ($\alpha/3$) |
| Resolution tolerance $\varepsilon_f$ | 0.20 (10% of the full range, range 2) |
| Per-basis sample size $n_2$ | 400 |
| Per-basis sample size $n_3$ | 482 |
| $\delta_2$, $\delta_3$ | 0.05, 0.05 |
| Cases | S1, S2, S3, S4 (S5 future) |
| Dimensions | C-1, C-2, C-3 |
| Prompts | P1, P2 |
| Repetitions | 3 |
| Model slots | 6 (5 active, 1 excluded) |
| Active slots | $5 \times 4 \times 2 \times 3 = 120$ |
| Excluded slots | $1 \times 4 \times 2 \times 3 = 24$ |
| Total slots | 144 |
| Failure categories | INTENDED_DESIGN_MISMATCH, STATISTICAL_INFEASIBLE, NUMERICAL_FAILURE |

The protocol SHA-256 digest recorded at design lock is given in Section 6.4.

# Appendix E: Glossary {-}

**Table S2.** Terms used in this paper.

| Term | Meaning |
|---|---|
| Basis (setting) | An index of a POVM in the measurement family |
| Compatible set | The set of states that reproduce the evidence |
| Structural non-identifiability | Non-uniqueness that persists for ideal probabilities |
| Property-level identifiability | The property takes one value on the whole compatible set |
| Identification interval | The range of a property over the compatible set |
| Statistically compatible set | States consistent with the confidence intervals of the counts |
| Resolved | The width of the statistical identification interval does not exceed $\varepsilon_f$ |
| Slot | One combination of model, case, prompt and repetition |
| Design lock | The moment at which the protocol hash is recorded |
| Amendment | A documented change to the protocol after the lock |

# Appendix F: Index of Figures {-}

**Table S3.** Figures of this paper. All figures are conceptual or computed illustrations; none presents data from an evaluation.

| Figure | Content | Nature |
|---|---|---|
| 1 | Program map | Conceptual |
| 2 | One-qubit illustration | Computed geometry |
| 3 | Compatible set and level sets | Conceptual |
| 4 | Reference case matrix | Conceptual |
| 5 | Clopper--Pearson half-width | Computed from the formula |
| 6 | Design sequence | Conceptual |
| 7 | Slot structure (144 slots) | Design arithmetic |
| 8 | Planned coverage | Conceptual |
| 9 | Failure categories | Conceptual |

# Appendix G: Checklist for Contributors {-}

A contribution that extends the framework is easiest to compare with the present one if it states the following.

1. The Hilbert space, the measurement family and the evidence regime.
2. The target property, and whether it is linear.
3. The definition of the correct answer, with the program or argument that computes it.
4. The statistical assurance, if finite samples are involved, with a proof or a citation of the construction.
5. The pre-registered thresholds, tolerances and sample sizes.
6. The frozen protocol, with an integrity digest recorded at lock.
7. The failure categories and the rule by which an outcome is assigned to each.
8. A statement of what the contribution does not claim.

# Appendix H: Reading Conventions for a Future Report {-}

This appendix states, in advance, how outcome patterns of a future evaluation are to be read. The statements are conditional. They do not describe any observed pattern.

**H.1 Pattern on S1 and S3 (C-1).** The two cases are the two polarities of the same question. If a reasoner judged correctly on only one of them, the pattern would indicate a bias towards one answer (a tendency to declare identifiability, or a tendency to declare non-identifiability) and not a recognition of the structure. Agreement on both is a necessary condition for the claim that the structure was recognised, and is not sufficient, because the correct pair of answers can also be produced by a fixed rule triggered by the wording of the prompts.

**H.2 Pattern on S4 (C-2).** The case S4 separates two readings of "the data do not determine the state." A reasoner that answers "the property cannot be determined" on S4 has treated non-identifiability of the state as non-identifiability of everything. A reasoner that answers "the property is determined, although the state is not" has applied the property-level definition. The diagnostic subset is informative only if the responses on S1 and S3 are also available, since they show whether the answer on S4 is part of a consistent treatment of properties.

**H.3 Pattern on S2 and S3 (C-3).** These two cases keep the structural status fixed and differ in resolution. A correct treatment should classify the remaining uncertainty on S2 as statistical, and should regard the property on S3 as determined to within the tolerance. A treatment that regards both as structural, or both as resolved, would be indistinguishable on this pair from one that ignores the sample size.

**H.4 Differences between prompts.** If the judgement for an instance depends on the prompt formulation, the dependence is itself a finding about the elicitation, and it affects the interpretation of every other pattern. The two formulations are therefore analysed separately before they are pooled.

**H.5 Variability between repetitions.** Three repetitions per prompt give a coarse view of sampling variability. Agreement across the repetitions is not evidence of correctness; disagreement is evidence that the judgement is not a stable property of the model under the query.

**H.6 Failure categories.** A non-zero count in any of the three failure categories is reported as such. A count in INTENDED_DESIGN_MISMATCH indicates a defect of the design to be corrected through an amendment. A count in STATISTICAL_INFEASIBLE is expected to occur with probability at most $\alpha$ per instance and does not by itself indicate a defect. A count in NUMERICAL_FAILURE indicates a limitation of the computation.

**H.7 What is not read from the results.** Agreement with the references on a small number of cases would not establish general competence in quantum information. Disagreement would not establish general incompetence. The cases are narrow by design.

# Appendix I: Notation {-}

**Table S4.** Symbols used in this paper.

| Symbol | Meaning |
|---|---|
| $\mathcal{H}$, $d$ | Hilbert space and its dimension |
| $\mathcal{D}(\mathcal{H})$ | Set of density operators |
| $E_{b,o}$ | POVM element of outcome $o$ in basis $b$ |
| $p_{b,o}$ | Outcome probability |
| $\mathcal{C}(p)$ | Compatible set for ideal evidence |
| $O$, $f_O$ | Observable and the linear property $\mathrm{Tr}(\rho O)$ |
| $I_O(p)$ | Identification interval |
| $k_b$, $n_b$ | Count and number of repetitions in basis $b$ |
| $[L_b, U_b]$ | Clopper--Pearson interval |
| $\alpha$, $\alpha_b$ | Overall and per-basis levels |
| $\mathcal{C}_{\mathrm{stat}}$ | Statistically compatible set |
| $I^{\mathrm{stat}}_O$ | Statistical identification interval |
| $\varepsilon_f$ | Resolution tolerance |
| $n_2$, $n_3$ | Per-basis sample sizes for S2 and S3 |
| $\delta_2$, $\delta_3$ | Pre-registered tolerances for S2 and S3 |
