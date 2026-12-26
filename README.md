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

Marked 2 flat, partial-flat (>20% 1s windows), or ceiling-saturated (>=50% samples at min/max) channels as `status=bad` in `*_channels.tsv` with `status_description`.
