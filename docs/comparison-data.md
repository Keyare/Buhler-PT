# Separate comparison ledger: public experimental reports

[Repository home](../README.md) · [Geometry exploration](geometry-exploration.md) · [Independent preprint](../pdfs/Buhler-PT3.51-main.pdf)

## Scope and provenance

This ledger reproduces the five public reports previously listed in the repository's separate geometry comparison. They describe inventor-reported force observations from Andrew Aurigema, Exodus Propulsion Technologies, at the Alternative Propulsion Engineering Conference (APEC). The links point to public recordings, not to GitHub or to independent peer-reviewed replication. **The reports are kept outside the independent core theory, manuscript, optional mathematical supplements and their original numerical verification.** They are not used to fit or calibrate that theory.

The entries below are descriptive source transcriptions retained from the earlier geometry comparison; their selection predates revision 3.51.2, and the repository does not contain a documented exhaustive search, sampling frame, inclusion/exclusion criteria or record of omitted experiments. They are a convenience set, not a literature review or representative set of experiments. The initial values are unchanged; this revision has not independently re-extracted the recordings or validated the force observations. A timestamp lets readers check the original presentation and context. The repository does not contain independently verified raw force time series, full apparatus metadata, uncertainty budgets, or a controlled sample for these five cases.

| Experiment / date | Primary public source | Reported on-state force | Reported active elements | Calculated descriptive force per reported element |
|---|---|---:|---|---:|
| X036, 24 June 2023 | [APEC laboratory update, 36:34](https://www.youtube.com/watch?v=MmdyO_fVsMk&t=2194s) | ~2 mN | one plate | ~2 mN |
| X034, 8 December 2023 (reported 9 December) | [APEC laboratory update, 5:33](https://www.youtube.com/watch?v=RPpVEKkNTkg&t=333s) | ~1.6 mN | one plate | ~1.6 mN |
| X043, 6 January 2024 | [APEC laboratory update, 4:37](https://www.youtube.com/watch?v=72wl7HNOeB4&t=277s) | ~10 mN | four cells | ~2.5 mN |
| X044, 3 February 2024 | [APEC laboratory update, 1:53:59](https://www.youtube.com/watch?v=o1TdNA9ac2k&t=6839s) | ~4.525 mN | two plates | ~2.2625 mN |
| X046, 30 March 2024 | [APEC laboratory update, 3:55:53](https://www.youtube.com/watch?v=rR5poHy9djY&t=14153s) | ~2.21 mN | one active plate | ~2.21 mN |

For X043 alone, the earlier transcription also records a reported area of approximately 10 in² **per cell**; the area is not established as common to the other configurations, nor does it define a standard plate. "Cell", "plate", "active element", and the mathematical "response site" used by PT3.51 are not interchangeable. Equivalent active interfaces, common load conditions, matched preparations, or an identical force normalization have not been established.

[Machine-readable comparison ledger (CSV)](comparison-data.csv) records the same five previously transcribed reports, with unknown fields explicitly marked. It is not a raw measurement dataset.

## Source-access check in revision 3.51.2

The five exact YouTube video IDs and timestamp links above were carried forward unchanged from the previous public ledger. An attempt to independently retrieve all five videos through the public web search/reader found no results for their exact video IDs and none of the five direct video URLs could be accessed by that reader. Searches for the conference dates and speaker yielded general conference/speaker information but no verified, timestamped excerpt establishing these specific readings. The [conference speaker profile](https://www.altpropulsion.com/people/andrew-aurigema/) and [company profile](https://ept.space/about/) provide context for the previously attributed source relationship; neither independently verifies an entry's instrument reading, apparatus, force calculation or uncertainty.

This is an access limitation, not evidence that the recordings are unavailable to the general public or that their claims are false. No transcript, timestamp excerpt, raw recording or force result was independently checked during this revision. The CSV identifies the status accordingly. To resolve provenance, a reviewer should view the exact recording segments, preserve the date, title, timestamp and reported unit/quantity, distinguish spoken reports from displayed raw instrument data, and record any discrepancies using the source ledger. Do not infer missing fields from unrelated experiments.

## Descriptive arithmetic, not a fitted baseline

For transparency, the arithmetic mean of the five nominal per-element numbers is (2 + 1.6 + 2.5 + 2.2625 + 2.21)/5 = 2.1145 mN, about 2.11 mN. The number of displayed digits reflects arithmetic only, not measurement precision. Dividing a reported aggregate force by active-element count assumes equal contribution for this descriptive statistic; it is not a measurement of individual cells.

The average is not an estimate from a representative statistical sample. The entries lack uncertainties and use different preparations and potentially different physical meanings of an active element. No statistically justified uncertainty or confidence interval for the underlying effect can be calculated from them. Multiplying the average by more elements would assume unchanged independent contributions, which the ledger does not establish. Multiplying this number by PT3.51's normalized force ratios would require a physically justified common model, verified response-site mapping, independent calibration and an experimental uncertainty budget; none is supplied by these reports.

## Evidence and metadata gaps

| Required evidence | Status in this ledger |
|---|---|
| Public primary-source links and stated experiment IDs | Retained previous transcriptions. Exact links attempted; recordings/transcripts not retrieved by the revision's public web reader. Exact claims/context remain independently unverified. |
| Force time series, instrument calibration, drift, noise and uncertainty | Not independently verified or supplied here. |
| Comparable charge distributions, electrical preparation, applied fields and retained states | Not established across the five cases. |
| Full geometry, materials, element/active-interface mapping and common area | Not established; the one reported cell area is not a general standard. |
| Environmental and apparatus controls, complete system boundary and reaction measurements | Not independently established for these reports in this ledger. |
| Independent replication and statistical representativeness | Not established. |
| Absolute model-force normalization or experimental fit | Not attempted. |

Readers seeking to establish a comparable dataset should archive the raw report, timestamp, experiment ID, apparatus details, complete force and energy/reaction records, measurement and processing methods, and uncertainties for each report. Do not fill undocumented fields with assumed values. New empirical observations should be added as a separate, traceable record rather than silently incorporated into the effective-theory calculations.

See the [validation manual](validation.md) for how an independently identified physical realization could be verified. See the [core literature and mathematical provenance](references.md) for the separate independent scientific references.
