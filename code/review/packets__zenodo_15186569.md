# Review packet: zenodo_15186569

- cid: zenodo:15186569 | family: snirf | census format: snirf | device: Artinis | licence: CC-BY-4.0 | census hours 18.72 | census participants 30
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/zenodo_15186569/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/f39c2bb7ec/scripts/fnirs_bids (commit f39c2bb7ec)
- dataset config: none (template defaults)

## Gate report
```json
{
 "id": "zenodo_15186569",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 2587,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 2320,
   "warning:JSON_KEY_RECOMMENDED": 262,
   "warning:EVENTS_TSV_MISSING": 5
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 113,
  "ok": 113,
  "data_exact": 113,
  "n_times_ok": 113,
  "time_equal": 113,
  "mne_ok": 113
 },
 "events": {
  "expected": 223,
  "tsv": 223,
  "src_stim_rows": 393,
  "duplicate_rows": 170,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [
  "subjects 29 (source BIDS sub- labels) vs census 24: census estimate differs"
 ],
 "privacy": {
  "n_files": 466,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 466,
 "bytes": 801696398,
 "subjects": 29,
 "hours": 11.556,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format snirf; formats seen {'snirf': 180, 'duplicates_by_fingerprint': 67, 'duplicates_across_entities': 67, 'added_from_listing': 0, 'listing_copies': 67}; selected 113; ok 113; fail 0; subjects 29 (census measured 24); hours 11.556; subject rules {'bids': 113}
- errors: 0
- first and last recordings (of 113):
  - {"bids": "sub-01/nirs/sub-01_task-lap01_nirs.snirf", "n_times_src": 8054, "n_times_out": 8054, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 8, "events_tsv": 4, "events_from": "snirf_stim", "fs": 25.0, "duration_s": 322.16, "pos_dim": 2, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 4, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 48}}
  - {"bids": "sub-02/nirs/sub-02_task-lap01_nirs.snirf", "n_times_src": 8136, "n_times_out": 8136, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 4, "events_tsv": 4, "events_from": "snirf_stim", "fs": 25.0, "duration_s": 325.44, "pos_dim": 2, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 4, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 48}}
  - {"bids": "sub-03/nirs/sub-03_task-lap01_nirs.snirf", "n_times_src": 7804, "n_times_out": 7804, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 4, "events_tsv": 4, "events_from": "snirf_stim", "fs": 25.0, "duration_s": 312.16, "pos_dim": 2, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 4, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 48}}
  - {"bids": "sub-22/nirs/sub-22_task-resting03_nirs.snirf", "n_times_src": 10443, "n_times_out": 10443, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "snirf_stim", "fs": 25.0, "duration_s": 417.72, "pos_dim": 2, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 4, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 48}}
  - {"bids": "sub-24/nirs/sub-24_task-resting03_nirs.snirf", "n_times_src": 10900, "n_times_out": 10900, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "snirf_stim", "fs": 25.0, "duration_s": 436.0, "pos_dim": 2, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 4, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 48}}
- aggregates over recordings: {'data_exact': 113, 'time_equal': 113, 'mne_ok': 113, 'optodes_differ_from_first_run': 0, 'pos_dim_2': 113, 'events_from_snirf_stim': 113}

## Tree (top level + first subject; tree total 466 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- sub-06
- sub-07
- sub-08
- sub-09
- sub-10
- sub-11
- sub-12
- sub-13
- sub-14
- sub-15
- sub-16
- sub-17
- sub-18
- sub-19
- sub-20

## dataset_description.json
```
{
  "Name": "Resident physician mental workload assessed with fNIRS",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Torres-Cuevas, Gerardo Enrique",
    "Martínez-Jiménez, Mario Aurelio",
    "Guevara, Edgar"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.5281/zenodo.15186569"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "f39c2bb7ec",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.5281/zenodo.15186569",
      "URL": "https://doi.org/10.5281/zenodo.15186569"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release (see SourceDatasets)."
}

```
## participants.tsv
```
participant_id	age	sex	handedness	PSCscore01	GSRscore01	PSCscore02	GSRscore02	PSCscore03	GSRscore03
sub-01	29	m	r	4	8	5	8	4	8
sub-02	26	m	r	6	15	5	15	9	15
sub-03	30	f	r	5	7	9	7	8	7
sub-04	31	f	r	5	13	4	13	7	13
sub-05	27	f	r	5	4	5	4	4	4
sub-06	28	f	r	7	15	9	15	9	15
sub-07	28	m	r	10	13	5	13	3	13
sub-08	29	m	r	5	11	4	11	4	11
sub-09	30	m	r	6	11	3	11	5	11
sub-10	28	m	l	10	17	11	17	10	17
sub-11	27	m	r	13	15	14	15	4	15
sub-12	27	m	r	7	15	11	15	7	15
sub-13	29	m	r	5	11	4	11	7	11
sub-14	27	m	r	9	15	13	15	9	15
sub-15	27	m	r	5	11	5	11	4	11
sub-16	26	m	r	13	15	14	15	14	15
sub-17	27	m	r	3	7	5	7	3	7
sub-18	26	m	r	7	11	13	11	15	11
sub-19	29	f	r	4	5	4	5	4	5
sub-20	27	m	r	13	11	4	11	14	11
sub-21	31	m	r	18	17	9	17	10	17
sub-22	33	m	r	4	9	11	9	10	9
sub-23	31	f	r	3	5	4	5	3	5
sub-24	30	f	r	4	7	6	7	6	7
sub-25	28	m	l	3	9	14	9	9	9
sub-26	28	m	r	5	9	5	9	5	9
sub-27	31	m	r	4	13	12	13	4	13
sub-28	33	m	l	7	15	5	15	8	15
sub-29	28	m	r	13	13	14	13	7	13

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  },
  "age": {
    "Description": "Age as given in the source (participants.tsv, or the recording file header)",
    "Units": "year"
  },
  "sex": {
    "Description": "Sex as given in the source"
  },
  "handedness": {
    "Description": "Handedness as given in the source"
  },
  "PSCscore01": {
    "Description": "PSCscore01 as given in the source per-subject table or folder layout"
  },
  "GSRscore01": {
    "Description": "GSRscore01 as given in the source per-subject table or folder layout"
  },
  "PSCscore02": {
    "Description": "PSCscore02 as given in the source per-subject table or folder layout"
  },
  "GSRscore02": {
    "Description": "GSRscore02 as given in the source per-subject table or folder layout"
  },
  "PSCscore03": {
    "Description": "PSCscore03 as given in the source per-subject table or folder layout"
  },
  "GSRscore03": {
    "Description": "GSRscore03 as given in the source per-subject table or folder layout"
  }
}

```
## README
```
# Resident physician mental workload assessed with fNIRS

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

Functional near-infrared spectroscopy (fNIRS) files acquired at the beginning (0h), in the middle (12h) and at the end of the resident physicians shift. Two different paradigms were carried out at each time point: resting-state and laparoscopic training. 22 long channels and 2 short-separation [...]

## Source

- Repository: zenodo (zenodo:15186569)
- Dataset DOI: https://doi.org/10.5281/zenodo.15186569
- URL: https://doi.org/10.5281/zenodo.15186569
- Creators (repository metadata): Torres-Cuevas, Gerardo Enrique; Martínez-Jiménez, Mario Aurelio; Guevara, Edgar
- Publication year: 2026
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)

## Contents of this copy

- Recordings converted: 113 of 113 selected (snirf files in the release); subjects: 29; total duration: 11.556 h.
- fNIRS recording files found by the census, by format: {'snirf': 180, 'duplicates_across_entities': 67, 'listing_copies': 67}. Only the snirf files were converted.
- 67 files hold the same data as another file (same signal fingerprint) and were converted once.
- Other files in the release, not converted (file type: count, from the census inventory): {'mp4': 88, 'csv': 14, 'yaml': 12, 'pdf': 6, 'mov': 2, 'xlsx': 1}. They stay available from the source repository.
- 67 recording(s) appear byte-identical under two different subject/session folders of the release; each is kept once (first by path order), so its true subject/session cannot be told from the release.
- Tasks (BIDS task labels): lap01, lap02, lap03, resting01, resting02, resting03.
- Device (census): Artinis.
- Wavelengths (census, nm): 757; 843.
- Signal type (census): BIDS channels.tsv units: V; raw CW intensity (SNIRF dataType 1).
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 5424}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 29 converted subjects. Columns age, sex, handedness, PSCscore01, GSRscore01, PSCscore02, GSRscore02, PSCscore03, GSRscore03 come from the source participants.tsv or the recording file headers (29 subjects).
- Census value, age range: 26.0-33.0 years (source: BIDS participants.tsv).
- Census value, population: Healthy (source: paper (gold)).

## Conversion

- SNIRF files were copied object by object (signals, time, probe, stimuli and auxiliary groups unchanged). Only /nirs/metaDataTags was rewritten: SubjectID set to the BIDS label, MeasurementDate reduced to year-month-01 (or set to unknown when the tag held no date), and tags outside a technical allow-list (units, manufacturer, model, software version, measurement time of day) dropped.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 113 of 113 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.

## Optode positions

- The source files store a flat 2-D probe layout (z = 0 or 2-D arrays only). optodes.tsv gives x, y of that layout with z n/a; these are layout coordinates, not anatomical positions.
- Census position class: (a) MNI / template 3D.

## Events

- 223 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- 170 stimulus rows repeat another row exactly (the source files carry duplicate stim groups, as Homer3 exports do); each event is listed once in events.tsv. The SNIRF files keep the source stim groups.
- Condition labels found by the census: L; A; B; C; D; E; F; G; H; I; J.

## Known gaps

- no associated paper identified.


```
## sample sub-01/nirs/sub-01_task-lap01_nirs.json
```
{
  "TaskName": "lap01",
  "SamplingFrequency": 25.0,
  "NIRSChannelCount": 48,
  "NIRSSourceOptodeCount": 10,
  "NIRSDetectorOptodeCount": 8,
  "RecordingDuration": 322.16,
  "RecordingType": "continuous"
}

```
## sample sub-01/nirs/sub-01_task-lap01_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 757	NIRSCWAMPLITUDE	S1	D1	757.0	n/a	good
S4_D1 757	NIRSCWAMPLITUDE	S4	D1	757.0	n/a	good
S3_D1 757	NIRSCWAMPLITUDE	S3	D1	757.0	n/a	good
S1_D2 757	NIRSCWAMPLITUDE	S1	D2	757.0	n/a	good
S2_D2 757	NIRSCWAMPLITUDE	S2	D2	757.0	n/a	good
S4_D2 757	NIRSCWAMPLITUDE	S4	D2	757.0	n/a	good
S5_D2 757	NIRSCWAMPLITUDE	S5	D2	757.0	n/a	good
S4_D3 757	NIRSCWAMPLITUDE	S4	D3	757.0	n/a	good
S5_D3 757	NIRSCWAMPLITUDE	S5	D3	757.0	n/a	good
S2_D4 757	NIRSCWAMPLITUDE	S2	D4	757.0	n/a	good
S5_D4 757	NIRSCWAMPLITUDE	S5	D4	757.0	n/a	good
S6_D4 757	NIRSCWAMPLITUDE	S6	D4	757.0	n/a	good
S7_D4 757	NIRSCWAMPLITUDE	S7	D4	757.0	n/a	good
S5_D5 757	NIRSCWAMPLITUDE	S5	D5	757.0	n/a	good
S6_D5 757	NIRSCWAMPLITUDE	S6	D5	757.0	n/a	good
S6_D6 757	NIRSCWAMPLITUDE	S6	D6	757.0	n/a	good
S7_D6 757	NIRSCWAMPLITUDE	S7	D6	757.0	n/a	good
S8_D6 757	NIRSCWAMPLITUDE	S8	D6	757.0	n/a	good
S9_D6 757	NIRSCWAMPLITUDE	S9	D6	757.0	n/a	good
S6_D7 757	NIRSCWAMPLITUDE	S6	D7	757.0	n/a	good
S8_D7 757	NIRSCWAMPLITUDE	S8	D7	757.0	n/a	good
S8_D8 757	NIRSCWAMPLITUDE	S8	D8	757.0	n/a	good
S9_D8 757	NIRSCWAMPLITUDE	S9	D8	757.0	n/a	good
S10_D8 757	NIRSCWAMPLITUDE	S10	D8	757.0	n/a	good
S1_D1 843	NIRSCWAMPLITUDE	S1	D1	843.0	n/a	good
S4_D1 843	NIRSCWAMPLITUDE	S4	D1	843.0	n/a	good
S3_D1 843	NIRSCWAMPLITUDE	S3	D1	843.0	n/a	good
S1_D2 843	NIRSCWAMPLITUDE	S1	D2	843.0	n/a	good
S2_D2 843	NIRSCWAMPLITUDE	S2	D2	843.0	n/a	good
S4_D2 843	NIRSCWAMPLITUDE	S4	D2	843.0	n/a	good
S5_D2 843	NIRSCWAMPLITUDE	S5	D
```
## sample sub-01/nirs/sub-01_task-lap01_events.tsv
```
onset	duration	trial_type	value
2.8	5.0	L	1.0
8.0	10.0	A	1.0
130.0	10.0	B	1.0
192.0	10.0	C	1.0

```
## sample sub-01/nirs/sub-01_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	-6.0	0.0	n/a	n/a	n/a	n/a
S2	source	-3.0	0.0	n/a	n/a	n/a	n/a
S3	source	-8.49999	2.59809	n/a	n/a	n/a	n/a
S4	source	-6.0	5.19618	n/a	n/a	n/a	n/a
S5	source	-3.0	5.19618	n/a	n/a	n/a	n/a
S6	source	0.0	5.19618	n/a	n/a	n/a	n/a
S7	source	0.0	0.0	n/a	n/a	n/a	n/a
S8	source	3.0	5.19618	n/a	n/a	n/a	n/a
S9	source	3.0	0.0	n/a	n/a	n/a	n/a
S10	source	5.49999	2.59809	n/a	n/a	n/a	n/a
D1	detector	-7.5	2.59809	n/a	n/a	n/a	n/a
D2	detector	-4.5	2.59809	n/a	n/a	n/a	n/a
D3	detector	-4.5	7.79427	n/a	n/a	n/a	n/a
D4	detector	-1.5	2.59809	n/a	n/a	n/a	n/a
D5	detector	-1.5	7.79427	n/a	n/a	n/a	n/a
D6	detector	1.5	2.59809	n/a	n/a	n/a	n/a
D7	detector	1.5	7.79427	n/a	n/a	n/a	n/a
D8	detector	4.5	2.59809	n/a	n/a	n/a	n/a

```
## sample sub-01/nirs/sub-01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "Only a flat 2-D probe layout (x, y; z absent or 0) is stored in the source file; z is n/a. These are layout coordinates, not anatomical positions, so no unit is given."
}

```
