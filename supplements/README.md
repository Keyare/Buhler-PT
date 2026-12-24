# Mathematical supplements to PT3.51

**Brad Hammerstron** · Independent researcher · Repository revision 3.52.0

These separate documents are mathematical illustrations under additional assumptions. The effective model and its validation requirements appear in the [main theory](../docs/theory.md) and [preprint source](../manuscript/main.tex). The proposed interaction remains unverified.

| Supplement | Source | Reproduction and data |
|---|---|---|
| [Illustrative orientational partition](rotor/README.md) | [PDF](../pdfs/Buhler-PT3.51-Supplement-A.pdf) · [LaTeX](rotor/partition.tex) | [Python](rotor/reproduce_rotor.py), [verification](rotor/results/verification.json), [CSV](rotor/results/rotor_expansion.csv) |
| [Illustrative quantum rank-two operator](quantum/README.md) | [PDF](../pdfs/Buhler-PT3.51-Supplement-B.pdf) · [LaTeX](quantum/rank_two.tex) | [Python](quantum/reproduce_quantum.py), [verification](quantum/results/verification.json), [CSV](quantum/results/spin.csv) |
| [Stark quenching and candidate 1151906](stark/README.md) | [Microwave comparison](stark/spectrum.md) | [Eleven candidates and analogs](stark/README.md#candidate-analogs), [CSV](stark/candidates.csv), [particle model](stark/candidate.py), [FIRAS fit](stark/firas.py) |

The original two supplementary results are derived mathematical checks for their respective defined examples and are not experimental results or physical predictions of the main hypothesis. The repository [bibliography](../docs/references.md) retains all prior references; model-specific references are included in the relevant supplement source. Follow the [preprint preparation guide](../manuscript/README.md) for building and checking the manuscript and each supplement before submission. No publication, peer-review, or experimental validation status is claimed.

