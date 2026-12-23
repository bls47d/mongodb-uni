# mongodb-uni

Data model for a university learning platform.\
An individual Advanced Databases (NoSQL) project by Orynbassar Adilgereiuly.

[Read the Assignment 3 report](docs/a3/A3_Adilgereiuly_Orynbassar_BDA-2510.pdf)

The university enrolls students and assigns instructors.\
Students access course materials and submit assignments.\
Instructors publish materials, review submissions, and assign grades.\
All sample documents are synthetic.

## Design

Seven domain entities map to six MongoDB collections.\
Each course is a one-trimester offering with embedded material metadata.\
Enrollments, assignments, and submissions use separate collections.

Each student has one current submission per assignment.\
Replacing that submission updates the same record and uses a version field.

Extended Reference supports course cards.\
Computed caches assignment progress.\
The three priority queries run without joins.\
The course roster uses `$lookup` to join enrollments with students.

### Domain relationships

![ERD](docs/a3/erd.png)

### MongoDB collections

![CRD](docs/a3/crd.png)

## Files

- [Report and diagrams](docs/a3) · ERD and CRD in PNG and vector PDF
- [Sample data](data/samples) · One Extended JSON document per collection
- [Queries](queries) · Three priority operations, roster lookup, and planned indexes
- [Sample checker](tools/verify_samples.py) · Offline validation
- [Study notes](STUDY.md) · Questions and assumptions to review

## Status

Run `python3 tools/verify_samples.py` from the repository root.\
The offline checks cover JSON, references, date wrappers, and selected bounds.\
Queries and indexes still need server testing for execution and performance.\
Query frequencies and latency targets are planning assumptions.

Each collection has one sample document.\
The assignment counters describe a larger dataset.\
Use a disposable database because the first query changes a sample submission.\
In Extended JSON, `$date` wrappers represent BSON dates.
