# mongodb-uni

University learning platform data modeling for Advanced Databases (NoSQL).
Individual project by Orynbassar Adilgereiuly.

[Read the Assignment 3 report](docs/a3/A3_Adilgereiuly_Orynbassar_GROUP.pdf)

The university enrolls students and assigns instructors. Students access
materials and assignments and submit work. Instructors publish content,
review submissions and assign grades. All samples are synthetic.

## Design

Seven domain entities become six collections. Learning-material metadata is
embedded in courses. Enrollments, assignments and submissions remain separate.
Each course represents one semester offering. Submission replacement updates
one current record per student-assignment pair and uses a version field.

Extended Reference supports course cards. Computed supports cached assignment
progress. The three priority query examples avoid lookups; a separate course
roster example demonstrates a justified lookup between enrollments and students.

### Domain relationships

![ERD](docs/a3/erd.png)

### MongoDB collections

![CRD](docs/a3/crd.png)

## Files

- `docs/a3/`: report, ERD and CRD, including PNG and vector PDF diagrams.
- `data/samples/`: one Extended JSON document per collection.
- `queries/`: top-three operation examples, roster lookup and planned indexes.
- `tools/verify_samples.py`: offline sample checks.
- `STUDY.md`: questions and assumptions to review.

## Status

Run `python3 tools/verify_samples.py` from the repository root. Offline checks
cover JSON, references, date wrappers and selected bounds. They do not prove
MongoDB execution or performance. Queries and indexes have not been run on a
server. Frequencies and latency targets are planning assumptions.

Samples are individual illustrative documents, not a full dataset. The
assignment counters describe a larger dataset and cannot be reproduced from
one sample per collection. `$date` wrappers represent BSON dates in Extended
JSON. The first query changes the sample submission; use a disposable database.

Before submission: add the group code, replace `GROUP` in the PDF filename,
complete the AI usage placeholder after reviewing the draft, and give the
instructor read access to this private repository. No LMS submission was made.
