[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000967-blue)](https://doi.org/10.82901/nemar.nm000967)

# Resident physician mental workload assessed with fNIRS

This BIDS-NIRS subset contains 50 raw fNIRS recordings from 22 resident physicians during a 24-hour shift. The recordings total 5.1947 hours. Coverage varies by participant and session.

## Source

Torres-Cuevas, Gerardo Enrique, Martínez-Jiménez, Mario Aurelio, and Guevara, Edgar (2026). *Resident physician mental workload assessed with fNIRS*. Zenodo, version 1.0.0. DOI 10.5281/zenodo.19442640. https://zenodo.org/records/19442640

Please cite the original dataset and this conversion. The data are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See LICENSE for the terms.

## Scope and limitations

The six recording archives contain 180 SNIRF files from 30 participants. The conversion inventory identifies 48 groups of repeated signal arrays across 130 files. Some span different participants, sessions or tasks. The release does not resolve which assignment is correct, so the conversion excludes every member of these groups. Eight participants have no remaining recording. The 50 retained arrays are distinct, but the source assignments cannot be independently confirmed.

The conversion omits all 90 videos, archive copies, protocol documents, source sidecars, coordinate tables and the separate timing table. It retains the corresponding 22 rows of the public participant table and derives events from SNIRF markers. No videos are needed to read the recordings.

## Sessions and tasks

The 27 participant sessions span three time points. Each session represents elapsed time in the same shift. The table gives recording counts. The lap task is the Origami Box Folding Exercise in a laparoscopic trainer. The resting task is eyes-closed rest.

| Session | Hours into shift | task-lap | task-resting |
| --- | ---: | ---: | ---: |
| ses-01 | 0 | 13 | 12 |
| ses-02 | 12 | 5 | 7 |
| ses-03 | 24 | 7 | 6 |

The participant table reports age, sex, handedness and task scores. PSC denotes the Procedure-Specific Checklist. The source spells the Global Rating Scale columns GSRscore. The suffixes 01, 02 and 03 correspond to the sessions above. Each participant has identical values across the three GSRscore columns, so they cannot measure within-shift change.

## Signals and events

The Artinis Medical Systems Brite MKII recorded prefrontal continuous-wave light intensity at 25 Hz. All 50 files retain this rate. Each contains 48 channels from 24 source-detector pairs at 757 and 843 nm, with 10 sources and 8 detectors. The converter preserved the samples and time vectors without filtering or resampling. The SNIRF SubjectID contains the numeric part of the BIDS label. MeasurementDate and MeasurementTime are set to “unknown”.

The source channel tables label intensity in volts, but the SNIRF files omit the unit and the calibration is unclear. The converted channel tables use n/a. The optode files describe a flat layout. Do not use its coordinate distances for Beer–Lambert conversion. The documented physical separations are 30 mm for 22 pairs and 15 mm for S3-D1 and S10-D8.

Only 24 of the 25 laparoscopic recordings contain markers. Their event tables contain 81 marker rows across runs after collapsing repeated stimulus entries within runs. The trial_type definitions in task-lap_events.json follow the source timing table. L marks the start of video recording. A through H indicate folding steps. The resting recordings have no event tables.

## Ethics

The authors added the following statement to [Zenodo version 2.0.0](https://doi.org/10.5281/zenodo.24124674). That record retains all 12 files of the converted release with matching checksums.

> Procedures were conducted in accordance with the Declaration of Helsinki and approved by the Institutional Review Board of the Hospital Central "Dr. Ignacio Morones Prieto" (CONBIOETICA-24-CEI-001-20160427). All participants provided written informed consent.

## Conversion and quality checks

The converter in code/conversion/ builds its file inventory from a local copy of the original release. The initial review in code/review/ describes the full 180-file candidate before duplicate exclusion. The conversion report covers the retained subset. The optional analysis scripts in code/processing/ are separate from the raw recordings. See derivatives/neuralreport/report.html for signal quality.

## Channel QC

In total 19 channel entries in 11 recordings have `status=bad`, with the reason in `status_description`.

- Two were marked earlier as flat or partly flat: `S8_D8 757` in `sub-02_ses-03_task-resting` and `S9_D8 757` in `sub-05_ses-03_task-lap`.
- Eight stay at the upper limit of the device. `sub-04_ses-03_task-lap`: `S10_D8 757`, `S10_D8 843`; `sub-07_ses-01_task-lap`: `S10_D8 757`, `S10_D8 843`; `sub-07_ses-01_task-resting`: `S10_D8 757`, `S10_D8 843`; `sub-15_ses-03_task-resting`: `S10_D8 757`, `S10_D8 843`.
- Nine receive too little light, and neither of two tests finds a heartbeat. `sub-02_ses-03_task-lap`: `S8_D8 757`; `sub-05_ses-03_task-lap`: `S8_D8 757`, `S9_D8 843`; `sub-05_ses-03_task-resting`: `S8_D8 757`, `S9_D8 757`, `S9_D8 843`; `sub-06_ses-02_task-resting`: `S10_D8 757`; `sub-14_ses-03_task-lap`: `S8_D7 757`; `sub-19_ses-01_task-lap`: `S1_D1 757`.

Two more receive little light but show a heartbeat in one of the tests and stay `good`: `S10_D8 757` in `sub-06_ses-02_task-lap` and `S6_D7 757` in `sub-14_ses-03_task-lap`.

## Upstream Version 2.0.0 (rev01) Comparison

Zenodo record `10.5281/zenodo.24124674` (v2.0.0) contains the exact same 12 source files (identical MD5 checksums) as v1.0.0 (`10.5281/zenodo.19442640`) plus one additional archive: `BIDS_compatible_rev01.zip` (`453,822,502` bytes, `md5:748eac4f29611a8114382caa4dc903af`, `1027` total entries, `180` `.snirf` files).

Direct HDF5 `dataTimeSeries` SHA-256 comparison across all 180 `.snirf` files in `BIDS_compatible_rev01.zip` shows:

- All 180 `.snirf` files have unique ZIP CRCs, but their signals are **not** unique.
- Only **98 unique `dataTimeSeries` SHA-256 payloads** exist across the 180 files:
  - **50 unambiguous payloads** appear exactly once and match our 50 retained v1.0.0 recordings (`overlap=50, v1_only=0`).
  - **48 payloads** appear **more than once** across different participant/session labels (`appears_once=0`, `appears_gt1=48`, totaling `130` repeated files), e.g., `sub-01_ses-12h_task-lap_nirs.snirf` == `sub-15_ses-12h_task-lap_nirs.snirf`, and `sub-01_ses-24h_task-lap_nirs.snirf` == `sub-07`, `sub-23`, and `sub-27`.

Because none of the 48 additional signal payloads in `rev01` can be unambiguously attributed to a single participant/session, this dataset retains the **50 unambiguous unique recordings** from v1.0.0.
