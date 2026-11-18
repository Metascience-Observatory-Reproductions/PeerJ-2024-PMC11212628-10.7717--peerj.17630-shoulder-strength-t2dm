# Reproducing data in "Shoulder muscle weakness and proprioceptive impairments in type 2 diabetes mellitus: exploring correlations for improved clinical management" with a random number generator

**Summary**
- All **4,730 cells** of the paper's supplementary spreadsheet Data S1 (172 rows: 86 "DM", then 86 "Asymptomatic"; 28 data columns) equal the output of one seeded NumPy program: `np.random.seed(0)`, then the columns in spreadsheet order. The only other cells are the "Group" labels and 86 "N/A" durations.
- The recipe is `np.random.normal(mean, sd, 86)` once per group and column (24 numeric columns, 4,128 cells), `abs(normal(6.5, 3.2, 86))` for Duration of Diabetes (86 cells), and a uniform draw compared with a cut-off for Gender, Smoking Status and Family History (516 cells).
- Every (mean, sd) is the "mean ± SD" printed in the paper's Tables 2 and 3. The spreadsheet's own means and SDs do not equal them (3 of 48 means, 4 of 48 SDs agree at two decimals).
- The paper presents the file as "raw measurements" of 172 participants and does not say the values were simulated. The strength-versus-proprioception correlations it reports (r from -0.12 to -0.49, all p < 0.001) are not in the spreadsheet (100 pairs: r from -0.25 to 0.22, none p < 0.001).

## Paper

Reddy R. S., Alshahrani M. S., ALMohiza M. A., Alkhamis B. A., Tedla J. S., Kakaraparthi V. N., Koura G. M., Mukherjee D., Alnakhli H. H., Ghulam H. S. H., Alqhtani R. S. "Shoulder muscle weakness and proprioceptive impairments in type 2 diabetes mellitus: exploring correlations for improved clinical management." *PeerJ* 2024; 12: e17630.
DOI: [10.7717/peerj.17630](https://doi.org/10.7717/peerj.17630) · Europe PMC: [PMC11212628](https://europepmc.org/article/PMC/PMC11212628)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The file is the journal's `peerj-12-17630-s001.xlsx`, listed as "Data S1 Raw Data" (sheet `Sheet1`, transcribed here as `PeerJ-2024-PMC11212628-10.7717--peerj.17630-shoulder-strength-t2dm.csv`, values unchanged). Columns: Group, Age, Gender, BMI, HbA1c Levels, Duration of Diabetes, Smoking Status, Physical Activity, Family History of Diabetes, 10 "Isometric Muscle Strength" columns and 10 "Shoulder Joint Reposition Sense" columns.

What the paper says about the data:
- Abstract, Methods: "A cross-sectional study enrolled 172 participants using the convenience sampling method, including 86 individuals with T2DM and an age-matched asymptomatic group (n = 86)."
- Participants: "A total of 164 participants, encompassing both individuals diagnosed with type 2 diabetes mellitus (T2DM) and age-matched, healthy asymptomatic individuals, were recruited" (the paper elsewhere gives 172).
- Data analysis: "The statistical analysis of the collected data were conducted using the IBM SPSS Statistics software (version 26; SPSS Inc., Armonk, NY, USA)."
- Data availability: "The raw measurements are available in Supplementary Files 1".
- Table 2 footnote: "Values are presented as mean ± standard deviation (SD) for continuous variables, and n (%) for categorical variables."
- The word "simulated" and any mention of generated or synthetic values do not appear in the article. The only mention of randomness is "the order of testing for each side (dominant and non-dominant) was randomized."

## Finding

```python
import numpy as np
np.random.seed(0)
N = lambda m, s: np.random.normal(m, s, 86)       # one call per group (DM, then Asymptomatic)
age    = np.r_[N(63.8, 8.32), N(62.99, 7.13)]
gender = np.random.random_sample(172) < 0.535      # True = "Male"
bmi    = np.r_[N(26.43, 4.23), N(24.91, 3.64)]
hba1c  = np.r_[N(7.23, 0.86), N(5.43, 0.46)]
duration = np.abs(N(6.5, 3.2))                     # DM rows only
smoker = np.random.random_sample(172) < 0.209      # True = "Smoker"
activity = np.r_[N(2.15, 1.56), N(3.92, 2.28)]
family = np.random.random_sample(172) < 0.674      # True = "Yes"
# then 10 strength columns and 10 joint-reposition-sense columns, each N(DM mean, sd), N(control mean, sd),
# in the order Flexion, Extension, Abduction, External rotation, Internal rotation x (Dominant, NonDominant)
```

- **Parameters.** Every mean and SD is a value printed in Table 2 (Age, BMI, HbA1c, Duration, Physical Activity) or Table 3 (strength and joint reposition sense). The cut-offs 0.535, 0.209 and 0.674 are the DM-group percentages of Table 2 (53.5% male, 20.9% smokers, 67.4% family history); any cut-off inside the interval printed by `replay.py` gives identical labels (roughly Gender 0.519-0.536, Smoking 0.203-0.214, Family history 0.674-0.678).
- **Duration.** The generated value 6.5 + 3.2 z is negative in 3 DM rows (sheet rows 3, 37, 87); the sheet holds its absolute value there. Those 3 cells carry 15 significant digits, all others 16.
- **One stream.** Seeded once, drawn in column order; the only draws between normal blocks are the three 172-draw uniform blocks.
- **Precision.** The spreadsheet stores unrounded values (12 to 19 decimals each). Each equals the generated value rounded to 16 significant digits; the unrounded difference is at most 7.1e-15.
- **No disclosure.** The paper does not say the values were simulated.

Run `python replay.py`. It prints, as its last line:

`4730 of 4730 claimed cells reproduced.`

(4,128 numeric, 86 Duration, 516 categorical.) It writes `compare.csv`.

## Published vs generated values

Eight of the 28 columns, first and last rows of each group, 4 decimals; the rest is in `compare.csv`. "JRS" is "Shoulder Joint Reposition Sense". The last column is one the screen did not flag.

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Group</th><th colspan="2">Age</th><th colspan="2">Gender</th><th colspan="2">BMI</th><th colspan="2">HbA1c Levels</th><th colspan="2">Duration of Diabetes</th><th colspan="2">Strength Flexion Dominant</th><th colspan="2">JRS Flexion Dominant</th><th colspan="2">JRS Internal Rotation NonDominant</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>DM</td><td>78.4769</td><td>78.4769</td><td>Male</td><td>Male</td><td>20.7861</td><td>20.7861</td><td>8.2006</td><td>8.2006</td><td>7.4181</td><td>7.4181</td><td>67.8431</td><td>67.8431</td><td>6.0821</td><td>6.0821</td><td>3.0224</td><td>3.0224</td></tr>
<tr><td>3</td><td>DM</td><td>67.1293</td><td>67.1293</td><td>Female</td><td>Female</td><td>20.7334</td><td>20.7334</td><td>7.6566</td><td>7.6566</td><td>0.9259</td><td>0.9259</td><td>51.4671</td><td>51.4671</td><td>6.3799</td><td>6.3799</td><td>8.7898</td><td>8.7898</td></tr>
<tr><td>4</td><td>DM</td><td>71.9431</td><td>71.9431</td><td>Male</td><td>Male</td><td>29.3647</td><td>29.3647</td><td>7.8934</td><td>7.8934</td><td>7.5149</td><td>7.5149</td><td>55.7525</td><td>55.7525</td><td>6.4998</td><td>6.4998</td><td>5.6361</td><td>5.6361</td></tr>
<tr><td>86</td><td>DM</td><td>76.1823</td><td>76.1823</td><td>Male</td><td>Male</td><td>28.8296</td><td>28.8296</td><td>7.3978</td><td>7.3978</td><td>14.4910</td><td>14.4910</td><td>47.0350</td><td>47.0350</td><td>3.6750</td><td>3.6750</td><td>6.1653</td><td>6.1653</td></tr>
<tr><td>87</td><td>DM</td><td>79.5738</td><td>79.5738</td><td>Male</td><td>Male</td><td>25.4881</td><td>25.4881</td><td>5.6979</td><td>5.6979</td><td>0.6850</td><td>0.6850</td><td>48.2497</td><td>48.2497</td><td>3.5634</td><td>3.5634</td><td>5.1918</td><td>5.1918</td></tr>
<tr><td>88</td><td>Asymptomatic</td><td>71.3947</td><td>71.3947</td><td>Female</td><td>Female</td><td>23.6235</td><td>23.6235</td><td>5.0946</td><td>5.0946</td><td>N/A</td><td></td><td>42.6905</td><td>42.6905</td><td>2.0450</td><td>2.0450</td><td>2.6192</td><td>2.6192</td></tr>
<tr><td>89</td><td>Asymptomatic</td><td>61.7071</td><td>61.7071</td><td>Male</td><td>Male</td><td>19.0260</td><td>19.0260</td><td>5.5204</td><td>5.5204</td><td>N/A</td><td></td><td>30.8853</td><td>30.8853</td><td>3.0053</td><td>3.0053</td><td>2.0061</td><td>2.0061</td></tr>
<tr><td>90</td><td>Asymptomatic</td><td>55.3555</td><td>55.3555</td><td>Female</td><td>Female</td><td>23.8477</td><td>23.8477</td><td>5.5932</td><td>5.5932</td><td>N/A</td><td></td><td>38.9937</td><td>38.9937</td><td>0.6645</td><td>0.6645</td><td>3.2714</td><td>3.2714</td></tr>
<tr><td>172</td><td>Asymptomatic</td><td>69.5557</td><td>69.5557</td><td>Male</td><td>Male</td><td>29.7117</td><td>29.7117</td><td>5.1537</td><td>5.1537</td><td>N/A</td><td></td><td>46.0458</td><td>46.0458</td><td>1.0656</td><td>1.0656</td><td>2.2994</td><td>2.2994</td></tr>
<tr><td>173</td><td>Asymptomatic</td><td>65.2625</td><td>65.2625</td><td>Female</td><td>Female</td><td>21.6980</td><td>21.6980</td><td>6.1440</td><td>6.1440</td><td>N/A</td><td></td><td>39.1240</td><td>39.1240</td><td>3.0390</td><td>3.0390</td><td>2.6687</td><td>2.6687</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Printed summaries are the generator's parameters.** The spreadsheet's group mean rounds to the printed mean in 3 of 48 group-column pairs and its SD to the printed SD in 4 of 48. The standardised gaps (sample mean - printed mean)/(SD/sqrt(86)) have mean -0.18 and SD 0.95, as draws from the printed distributions give.
2. **Table 2 counts differ from the spreadsheet.** Male DM/control: printed 46/40, spreadsheet 48/46. Smokers: printed 18/12, spreadsheet 16/21. Family history "Yes": printed 58/32, spreadsheet 60/52.
3. **Table 3 is internally inconsistent.** Of 19 rows with printed values, the "Mean difference" equals the difference of the printed means in 2, the "Standard error" equals sqrt(sd1²/86 + sd2²/86) in 2, and "Cohens-d" equals the pooled-SD value in 0. Flexion Dominant: printed 10.44, 1.42, 7.37; computed 10.44, 1.25, 1.28. The Abduction NonDominant row has these cells blank.
4. **Table 2 p-values.** From the printed means and SDs, BMI gives p = 0.0125 (printed "<0.001"); on the spreadsheet rows p = 0.252. Age gives p = 0.494 both ways (printed 0.383). Chi-square on the printed counts gives Gender 0.36 (printed 0.296), Smoking 0.228 (0.235).
5. **Correlations.** Within the 86 DM rows, the 10 same-movement strength/JRS pairs have r from -0.07 to 0.10, and 4 of 100 strength/JRS pairs have p < 0.05, none p < 0.001. Only 2 of 300 column pairs have |r| > 0.3. The paper (Results, Fig. 3): "The correlation coefficients ranged from −0.12 to −0.48 for the dominant arm and from −0.15 to −0.49 for the non-dominant arm, all with p-values below 0.001."
6. **Categorical cut-offs.** A single cut-off separates all 172 labels of each column: for unrelated labels the chance of that is 1 in 10^50 (Gender), 10^38 (Smoking), 10^47 (Family history).
7. **Block positions.** In the plain standard-normal stream of seed 0, Age is at 0, BMI 306, HbA1c 478, Duration 650, Physical Activity 866 and the 20 strength and JRS columns at 1174 + 172k.

## Not explained

- **How the values entered the paper.** The match shows equality with a generator's output, not how the numbers arose. An undisclosed simulation, a placeholder file, or a process we cannot see are all compatible with it.
- **Table 3's mean differences, standard errors and Cohen's d** (observation 3) follow from neither the printed means nor the spreadsheet.
- **Categorical cut-offs** are fitted (observation 6); whether `choice(..., p=...)` or a comparison was used is not shown.
- **Table 2 counts and the "164" vs "172" participants** (observation 2; Participants) are unexplained.
- **Not generated, not claimed:** the "Group" labels and the 86 "N/A" durations of the control rows.

## Open checks

- Fig. 3 (the correlation figure) was not examined; only the text's ranges were compared.
- No earlier version (thesis, preprint) by the same authors was searched for or compared.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-10).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

Same group (shared King Khalid University affiliation in the XML). Each of the first 13 repositories reports the same kind of match: a supplementary workbook equal to seeded legacy NumPy draws (seed 0 or 42) with the means and SDs printed in that paper's tables.

- [PLOS-One-2024-PMC10871501-10.1371--journal.pone.0298625-hip-oa-raw-data](https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2024-PMC10871501-10.1371--journal.pone.0298625-hip-oa-raw-data): Alkhamis et al. (2024), *PLOS ONE*, doi:10.1371/journal.pone.0298625. Shared authors: Alkhamis, Reddy, Alshahrani, Koura, Mukherjee.
- [J-Orthop-Surg-Res-2025-PMC11829552-10.1186--s13018-025-05572-y-ra-cervical-proprioception](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC11829552-10.1186--s13018-025-05572-y-ra-cervical-proprioception): Alkhamis et al. (2025), *J Orthop Surg Res*, doi:10.1186/s13018-025-05572-y. Shared authors: Alkhamis, Koura, Reddy.
- [Frontiers-in-Public-Health-2024-PMC11416960-10.3389--fpubh.2024.1415882-physiotherapy-older-adults](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Public-Health-2024-PMC11416960-10.3389--fpubh.2024.1415882-physiotherapy-older-adults): Reddy et al. (2024), *Front Public Health*, doi:10.3389/fpubh.2024.1415882. Shared authors: Reddy, Alshahrani, Alkhamis, Tedla, ALMohiza, Koura, Alnakhli, Mukherjee.
- [J-Orthop-Surg-Res-2025-PMC11907991-10.1186--s13018-025-05683-6-hypermobility-lumbar-proprioception](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC11907991-10.1186--s13018-025-05683-6-hypermobility-lumbar-proprioception): ALMohiza et al. (2025), *J Orthop Surg Res*, doi:10.1186/s13018-025-05683-6. Shared authors: ALMohiza, Reddy.
- [Front-Bioeng-Biotechnol-2025-PMC12457825-10.3389--fbioe.2025.1622679-fibromyalgia-proprioception](https://github.com/Metascience-Observatory-Reproductions/Front-Bioeng-Biotechnol-2025-PMC12457825-10.3389--fbioe.2025.1622679-fibromyalgia-proprioception): Kandakurti et al. (2025), *Front Bioeng Biotechnol*, doi:10.3389/fbioe.2025.1622679. Shared authors: Reddy, Alnakhli, Alkhamis, Koura, ALMohiza, Mukherjee.
- [Frontiers-in-Neurology-2025-PMC12133549-10.3389--fneur.2025.1601778-tdcs-parkinsonism](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Neurology-2025-PMC12133549-10.3389--fneur.2025.1601778-tdcs-parkinsonism): Reddy et al. (2025), *Front Neurol*, doi:10.3389/fneur.2025.1601778. Shared authors: Reddy, Tedla, Kakaraparthi.
- [J-Orthop-Surg-Res-2025-PMC12254988-10.1186--s13018-025-06054-x-acl-physical-therapy](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC12254988-10.1186--s13018-025-06054-x-acl-physical-therapy): Alqahtani et al. (2025), *J Orthop Surg Res*, doi:10.1186/s13018-025-06054-x. Shared authors: Alnakhli, Reddy.
- [Frontiers-in-Medicine-2026-PMC13066311-10.3389--fmed.2026.1760680-tka-asymmetry-raw-data](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Medicine-2026-PMC13066311-10.3389--fmed.2026.1760680-tka-asymmetry-raw-data): Koura et al. (2026), *Front Med*, doi:10.3389/fmed.2026.1760680. Shared authors: Koura, Reddy.
- [Front-Aging-Neurosci-2025-PMC12230001-10.3389--fnagi.2025.1615399-t2dm-proprioception-sway](https://github.com/Metascience-Observatory-Reproductions/Front-Aging-Neurosci-2025-PMC12230001-10.3389--fnagi.2025.1615399-t2dm-proprioception-sway): Kardm et al. (2025), *Front Aging Neurosci*, doi:10.3389/fnagi.2025.1615399. Shared authors: Alnakhli, Alkhamis, Reddy.
- [Frontiers-in-Pediatrics-2025-PMC12198138-10.3389--fped.2025.1595125-scoliosis-balance](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Pediatrics-2025-PMC12198138-10.3389--fped.2025.1595125-scoliosis-balance): Koura et al. (2025), *Front Pediatr*, doi:10.3389/fped.2025.1595125. Shared authors: Koura, Reddy, Alshahrani.
- [PLOS-One-2025-PMC12161550-10.1371--journal.pone.0323457-cervicocephalic-kinesthesia](https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2025-PMC12161550-10.1371--journal.pone.0323457-cervicocephalic-kinesthesia): Anand et al. (2025), *PLOS One*, doi:10.1371/journal.pone.0323457. Shared authors: Mukherjee, Koura, Reddy.
- [Frontiers-in-Public-Health-2025-PMC11782224-10.3389--fpubh.2025.1497079-clbp-posture-demographics](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Public-Health-2025-PMC11782224-10.3389--fpubh.2025.1497079-clbp-posture-demographics): Alshahrani et al. (2025), *Front Public Health*, doi:10.3389/fpubh.2025.1497079. Shared authors: Reddy.
- [Frontiers-in-Psychiatry-2025-PMC12170642-10.3389--fpsyt.2025.1610894-falls-balance-cognition](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Psychiatry-2025-PMC12170642-10.3389--fpsyt.2025.1610894-falls-balance-cognition): Alkhamis et al. (2025), *Front Psychiatry*, doi:10.3389/fpsyt.2025.1610894. Shared authors: Alkhamis, Almohiza, Alshahrani, Alnakhli, Koura, Mukherjee, Reddy.
- Related flagged paper (no reproduction repo yet): Alhefzi et al. (2026), *Front Bioeng Biotechnol*, doi:10.3389/fbioe.2026.1762965; shared authors Reddy, Mukherjee, Alkhamis, Koura.
- Related flagged paper (no reproduction repo yet): Raizah et al. (2026), *Front Med*, doi:10.3389/fmed.2026.1743180; shared authors Reddy, Alshahrani, Alkhamis, Koura, Mukherjee.
- Related flagged paper (no reproduction repo yet): Alkhamis et al. (2026), *Front Med*, doi:10.3389/fmed.2026.1772639; shared authors Alkhamis, Reddy.
- Related flagged paper (no reproduction repo yet): Alshahrani et al. (2025), *Front Aging Neurosci*, doi:10.3389/fnagi.2025.1656854; shared authors Alshahrani, Reddy.
- Related flagged paper (no reproduction repo yet): Kardm et al. (2026), *Front Public Health*, doi:10.3389/fpubh.2026.1689311; shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Reddy et al. (2025), *PeerJ*, doi:10.7717/peerj.20372; shared authors Reddy, Alshahrani, Alnakhli, Alkhamis, Koura, Mukherjee, Alqhtani.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

## Technical notes

- NumPy's legacy `RandomState` turns pairs of uniform doubles into pairs of normals (polar method), so a uniform block of 172 doubles shows up in the plain normal stream as a gap of about 134 positions (134, 130 and 136 here, depending on rejections). `replay.py` draws the 172 uniforms directly, which is what places every later block.
- The screen flagged 20 columns (3,440 cells) as `numpy_legacy:normal:even`; Duration, four JRS columns and the categorical columns are additional.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | peerj-12-17630-s001.xlsx [Sheet1], column 'Age' | `np.random.seed(0)`, then `np.random.normal(63.8, 8.32, 86)` | — | 0–85 | 86 of 86 |
| F1B2 | peerj-12-17630-s001.xlsx [Sheet1], column 'Age' | `np.random.seed(0)`, then `np.random.normal(62.99, 7.13, 172)` | — | 86–171 | 86 of 86 |
| F1B3 | peerj-12-17630-s001.xlsx [Sheet1], column 'BMI' | `np.random.seed(0)`, then `np.random.normal(26.43, 4.23, 392)` | — | 306–391 | 86 of 86 |
| F1B4 | peerj-12-17630-s001.xlsx [Sheet1], column 'BMI' | `np.random.seed(0)`, then `np.random.normal(24.91, 3.64, 478)` | — | 392–477 | 86 of 86 |
| F1B5 | peerj-12-17630-s001.xlsx [Sheet1], column 'HbA1c Levels' | `np.random.seed(0)`, then `np.random.normal(7.23, 0.86, 564)` | — | 478–563 | 86 of 86 |
| F1B6 | peerj-12-17630-s001.xlsx [Sheet1], column 'HbA1c Levels' | `np.random.seed(0)`, then `np.random.normal(5.43, 0.46, 650)` | — | 564–649 | 86 of 86 |
| F1B7 | peerj-12-17630-s001.xlsx [Sheet1], column 'Physical Activity' | `np.random.seed(0)`, then `np.random.normal(2.15, 1.56, 952)` | — | 866–951 | 86 of 86 |
| F1B8 | peerj-12-17630-s001.xlsx [Sheet1], column 'Physical Activity' | `np.random.seed(0)`, then `np.random.normal(3.92, 2.28, 1038)` | — | 952–1037 | 86 of 86 |
| F1B9 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Flexion Dominant' | `np.random.seed(0)`, then `np.random.normal(52.12, 8.63, 1260)` | — | 1174–1259 | 86 of 86 |
| F1B10 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Flexion Dominant' | `np.random.seed(0)`, then `np.random.normal(41.68, 7.68, 1346)` | — | 1260–1345 | 86 of 86 |
| F1B11 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Flexion NonDominant' | `np.random.seed(0)`, then `np.random.normal(50.23, 8.86, 1432)` | — | 1346–1431 | 86 of 86 |
| F1B12 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Flexion NonDominant' | `np.random.seed(0)`, then `np.random.normal(39.78, 8.67, 1518)` | — | 1432–1517 | 86 of 86 |
| F1B13 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Extension Dominant' | `np.random.seed(0)`, then `np.random.normal(66.35, 10.34, 1604)` | — | 1518–1603 | 86 of 86 |
| F1B14 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Extension Dominant' | `np.random.seed(0)`, then `np.random.normal(59.73, 9.45, 1690)` | — | 1604–1689 | 86 of 86 |
| F1B15 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Extension NonDominant' | `np.random.seed(0)`, then `np.random.normal(64.36, 9.87, 1776)` | — | 1690–1775 | 86 of 86 |
| F1B16 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Extension NonDominant' | `np.random.seed(0)`, then `np.random.normal(51.56, 8.98, 1862)` | — | 1776–1861 | 86 of 86 |
| F1B17 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Abduction Dominant' | `np.random.seed(0)`, then `np.random.normal(41.23, 8.64, 1948)` | — | 1862–1947 | 86 of 86 |
| F1B18 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Abduction Dominant' | `np.random.seed(0)`, then `np.random.normal(35.68, 7.45, 2034)` | — | 1948–2033 | 86 of 86 |
| F1B19 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Abduction NonDominant' | `np.random.seed(0)`, then `np.random.normal(37.56, 9.87, 2120)` | — | 2034–2119 | 86 of 86 |
| F1B20 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Abduction NonDominant' | `np.random.seed(0)`, then `np.random.normal(32.78, 8.76, 2206)` | — | 2120–2205 | 86 of 86 |
| F1B21 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength External Rotation Dominant' | `np.random.seed(0)`, then `np.random.normal(32.13, 6.78, 2292)` | — | 2206–2291 | 86 of 86 |
| F1B22 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength External Rotation Dominant' | `np.random.seed(0)`, then `np.random.normal(28.74, 6.54, 2378)` | — | 2292–2377 | 86 of 86 |
| F1B23 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength External Rotation NonDominant' | `np.random.seed(0)`, then `np.random.normal(29.56, 6.87, 2464)` | — | 2378–2463 | 86 of 86 |
| F1B24 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength External Rotation NonDominant' | `np.random.seed(0)`, then `np.random.normal(23.56, 7.86, 2550)` | — | 2464–2549 | 86 of 86 |
| F1B25 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Internal Rotation Dominant' | `np.random.seed(0)`, then `np.random.normal(25.67, 5.67, 2636)` | — | 2550–2635 | 86 of 86 |
| F1B26 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Internal Rotation Dominant' | `np.random.seed(0)`, then `np.random.normal(20.23, 5.67, 2722)` | — | 2636–2721 | 86 of 86 |
| F1B27 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Internal Rotation NonDominant' | `np.random.seed(0)`, then `np.random.normal(21.65, 6.78, 2808)` | — | 2722–2807 | 86 of 86 |
| F1B28 | peerj-12-17630-s001.xlsx [Sheet1], column 'Isometric Muscle Strength Internal Rotation NonDominant' | `np.random.seed(0)`, then `np.random.normal(18.87, 6.21, 2894)` | — | 2808–2893 | 86 of 86 |
| F1B29 | peerj-12-17630-s001.xlsx [Sheet1], column 'Shoulder Joint Reposition Sense Flexion Dominant' | `np.random.seed(0)`, then `np.random.normal(4.35, 1.34, 2980)` | — | 2894–2979 | 86 of 86 |
| F1B30 | peerj-12-17630-s001.xlsx [Sheet1], column 'Shoulder Joint Reposition Sense Flexion Dominant' | `np.random.seed(0)`, then `np.random.normal(2.34, 0.78, 3066)` | — | 2980–3065 | 86 of 86 |
| F1B31 | peerj-12-17630-s001.xlsx [Sheet1], column 'Shoulder Joint Reposition Sense Flexion NonDominant' | `np.random.seed(0)`, then `np.random.normal(4.98, 1.34, 3152)` | — | 3066–3151 | 86 of 86 |
| F1B32 | peerj-12-17630-s001.xlsx [Sheet1], column 'Shoulder Joint Reposition Sense Flexion NonDominant' | `np.random.seed(0)`, then `np.random.normal(2.56, 0.89, 3238)` | — | 3152–3237 | 86 of 86 |
| F1B33 | peerj-12-17630-s001.xlsx [Sheet1], column 'Shoulder Joint Reposition Sense Extension Dominant' | `np.random.seed(0)`, then `np.random.normal(5.34, 1.98, 3324)` | — | 3238–3323 | 86 of 86 |
| F1B34 | peerj-12-17630-s001.xlsx [Sheet1], column 'Shoulder Joint Reposition Sense Extension Dominant' | `np.random.seed(0)`, then `np.random.normal(2.23, 0.45, 3410)` | — | 3324–3409 | 86 of 86 |
| F1B35 | peerj-12-17630-s001.xlsx [Sheet1], column 'Shoulder Joint Reposition Sense Extension NonDominant' | `np.random.seed(0)`, then `np.random.normal(5.98, 1.23, 3496)` | — | 3410–3495 | 86 of 86 |
| F1B36 | peerj-12-17630-s001.xlsx [Sheet1], column 'Shoulder Joint Reposition Sense Extension NonDominant' | `np.random.seed(0)`, then `np.random.normal(2.56, 0.45, 3582)` | — | 3496–3581 | 86 of 86 |
| F1B37 | peerj-12-17630-s001.xlsx [Sheet1], column 'Shoulder Joint Reposition Sense Abduction Dominant' | `np.random.seed(0)`, then `np.random.normal(4.67, 1.1, 3668)` | — | 3582–3667 | 86 of 86 |
| F1B38 | peerj-12-17630-s001.xlsx [Sheet1], column 'Shoulder Joint Reposition Sense Abduction Dominant' | `np.random.seed(0)`, then `np.random.normal(1.36, 0.34, 3754)` | — | 3668–3753 | 86 of 86 |
| F1B39 | peerj-12-17630-s001.xlsx [Sheet1], column 'Shoulder Joint Reposition Sense Abduction NonDominant' | `np.random.seed(0)`, then `np.random.normal(4.98, 1.23, 3840)` | — | 3754–3839 | 86 of 86 |
| F1B40 | peerj-12-17630-s001.xlsx [Sheet1], column 'Shoulder Joint Reposition Sense Abduction NonDominant' | `np.random.seed(0)`, then `np.random.normal(1.93, 0.55, 3926)` | — | 3840–3925 | 86 of 86 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PeerJ-2024-PMC11212628-10.7717--peerj.17630-shoulder-strength-t2dm.csv` | Data S1 transcribed, paper's column names |
| `replay.py` | regenerates every cell with NumPy, writes `compare.csv`, exits non-zero on any mismatch |
| `compare.csv` | published, generated, diff for each column |
| `checks.py` | the supporting observations above (uses SciPy) |
| `transcribe.py` | optional: rebuilds the CSV from `sources/peerj-12-17630-s001.xlsx` (not distributed) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The Deanship of Research and Graduate Studies at King Khalid University funded this work through the Large Research Project under grant number RGP2/23/45. The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
