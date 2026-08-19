Overview

PlaceMux Task 22 implements the matching intelligence layer required to compare verified student skill scores against company-defined job skill thresholds.

The system supports:

L1-L100 job skill thresholds

Threshold validation

Threshold-to-competency mapping

Student-job match vector generation

Threshold eligibility decisions

Explainable match results

Batch matching across real-shaped sample data

Baseline comparison

Precision, recall and false-positive-rate evaluation

Automated testing

Persisted matching results

End-to-end demonstration

The goal is to make job matching measurable, explainable and suitable for downstream integration with a matching service.

Task Objective

A company should be able to define a job with minimum skill thresholds such as:

Skill

Required Level

Python

L70

SQL

L60

Machine Learning

L75

Git

L55

A student has verified skill scores such as:

Skill

Student Score

Python

85

SQL

72

Machine Learning

78

Git

75

The system compares the student's verified scores with the job thresholds and generates:

Match vector

Match score

Threshold eligibility

Passed skills

Failed skills

Skill gaps

Plain-English explanation

Key Features

1. Threshold Validation

Job thresholds are validated against the allowed L1-L100 range.

Valid examples:

L1

L50

L75

L100

Invalid examples:

L0

L101

Negative values

Non-numeric values

Invalid L-level strings

The validator also detects:

Missing job IDs

Missing skills

Missing thresholds

Missing required columns

Duplicate job-skill definitions

Invalid threshold values

2. Threshold-to-Competency Mapping

Threshold values are mapped to competency representations:

Threshold

Competency

L1-L20

Beginner

L21-L40

Basic

L41-L60

Intermediate

L61-L80

Advanced

L81-L100

Expert

Example:

L15 -> Beginner
L35 -> Basic
L55 -> Intermediate
L70 -> Advanced
L90 -> Expert

3. Match Vector Generation

For every required job skill:

match_value = min(student_score / threshold, 1.0)

A skill passes the threshold when:

student_score >= threshold

Example:

Student Python score = 85
Job Python threshold = 70

85 / 70 = 1.21
Capped match value = 1.0

If:

Student Machine Learning score = 72
Required threshold = 75

72 / 75 = 0.96

The resulting vector could be:

[1.0, 1.0, 0.96, 1.0]

Threshold Eligibility

A student is considered threshold-eligible only when every mandatory job skill threshold is satisfied.

Example:

Python              85 >= 70    PASS
SQL                 72 >= 60    PASS
Machine Learning    78 >= 75    PASS
Git                 75 >= 55    PASS

Result:

Threshold Eligible: True
Decision: MATCH

If even one mandatory threshold fails:

Python              55 < 70     FAIL
SQL                 60 >= 60    PASS
Machine Learning    45 < 75     FAIL
Git                 65 >= 55    PASS

Result:

Threshold Eligible: False
Decision: NO_MATCH

Explainability

Every match decision provides a plain-English explanation.

Example:

python: Student score 55 is below required threshold 70 by 15 points - FAIL.

sql: Student score 60 >= required threshold 60 - PASS.

machine_learning: Student score 45 is below required threshold 75 by 30 points - FAIL.

git: Student score 65 >= required threshold 55 - PASS.

The system therefore does not return only a black-box score.

It explains:

Which skill passed

Which skill failed

Student score

Required threshold

Skill gap

Final decision

Dataset

The project uses real-shaped sample data designed to represent a job marketplace.

Students

File:

data/students.csv

Contains:

50 students

Verified skill scores from L1-L100

Multiple technical skills

Jobs

File:

data/jobs.csv

Contains:

20 jobs

Company names

Job titles

Job descriptions

Job Thresholds

File:

data/job_thresholds.csv

Contains job-specific mandatory skill thresholds.

Each record contains:

job_id
skill
threshold

The sample dataset contains 79 threshold records.

All provided threshold values are within the valid L1-L100 range.

Batch Matching

The system evaluates every student against every job.

Dataset size:

Students = 50
Jobs = 20

Total combinations:

50 x 20 = 1000

Batch matching generated:

1000 student-job combinations

Results:

Threshold eligible matches = 402
No matches = 598
Average match score = 93.94%

Baseline

A simple overlap baseline is implemented for comparison.

The baseline considers a candidate a match when at least 75% of required skills pass their thresholds.

This provides a simple reference point before evaluating the strict threshold matcher.

Evaluation Metrics

The system evaluates:

Accuracy

Precision

Recall

False Positive Rate

Confusion Matrix

Evaluation dataset:

1000 student-job combinations

Implemented Threshold Matcher

Accuracy:            1.0000
Precision:           1.0000
Recall:              1.0000
False Positive Rate: 0.0000

Confusion matrix:

True Positive:   402
True Negative:   598
False Positive:    0
False Negative:    0

Baseline

Accuracy:            0.9000
Precision:           0.8008
Recall:              1.0000
False Positive Rate: 0.1672

Interpretation

The implemented matcher strictly enforces the defined threshold eligibility rule.

Therefore, its 100% rule-consistency metrics are expected because the evaluation ground truth is defined using the same threshold eligibility rule.

The baseline demonstrates why simple skill-overlap ranking can produce false positives.

The baseline false-positive rate is 16.72%, while the strict threshold matcher produces 0% false-positive rate under the defined eligibility rule.

This distinction is important for a hiring system where mandatory skill requirements should be enforced explicitly.

Project Structure

Task22_PlaceMux_Match_Vectors/
│
├── data/
│   ├── students.csv
│   ├── jobs.csv
│   └── job_thresholds.csv
│
├── src/
│   ├── __init__.py
│   ├── threshold_validator.py
│   ├── competency_mapper.py
│   ├── vectorizer.py
│   ├── matcher.py
│   └── batch_matching.py
│
├── tests/
│   ├── test_threshold_validator.py
│   ├── test_competency_mapper.py
│   ├── test_vectorizer.py
│   └── test_matcher.py
│
├── outputs/
│   ├── match_results.csv
│   ├── batch_summary.json
│   └── metrics.json
│
├── main.py
├── conftest.py
├── requirements.txt
├── .gitignore
└── README.md

Technology Stack

Python 3.11

pandas

NumPy

scikit-learn

pytest

FastAPI

Uvicorn

Pydantic

Installation

1. Clone the repository

git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Task22_PlaceMux_Match_Vectors

2. Create virtual environment

Windows:

python -m venv venv

3. Activate virtual environment

PowerShell:

.\venv\Scripts\Activate.ps1

4. Install dependencies

pip install -r requirements.txt

Requirements

The project uses:

pandas
numpy
scikit-learn
pytest
fastapi
uvicorn
pydantic

Running the Project

End-to-End Demo

Run:

python main.py

The demo:

Validates job thresholds

Loads student and job data

Selects a student and job

Generates a match vector

Calculates match score

Checks threshold eligibility

Displays explanations

Displays the final decision

Example:

PLACEMUX TASK 22
MATCHING INTELLIGENCE DEMO

[1] VALIDATING JOB THRESHOLDS
Threshold validation: PASSED

[2] LOADING SAMPLE DATA
Students loaded: 50
Jobs loaded: 20

[3] MATCHING
Student: S001
Job: J001

[4] MATCH RESULT

Python              85 / 70    PASS
SQL                 72 / 60    PASS
Machine Learning    78 / 75    PASS
Git                 75 / 55    PASS

Match Score:        100.00%
Passed Skills:      4/4
Threshold Eligible: True
Decision:           MATCH

Threshold Validation

Run:

python src/threshold_validator.py

Expected result:

Valid: True
Invalid records: 0
All job thresholds are valid.
Allowed range: L1 - L100

Competency Mapping

Run:

python src/competency_mapper.py

Example:

L10 -> Beginner
L25 -> Basic
L50 -> Intermediate
L70 -> Advanced
L90 -> Expert

Match Vector Demo

Run:

python src/vectorizer.py

The system compares a student's verified scores against a job's required thresholds.

Example vector:

[1.0, 1.0, 0.96, 1.0]

Matching Demo

Because the project uses package imports, run the matcher as a module:

python -m src.matcher

The command demonstrates:

Successful match

Failed threshold match

Skill-level gaps

Explainable decision

Match vector

Batch Matching

Run:

python -m src.batch_matching

This evaluates:

50 students x 20 jobs = 1000 combinations

Outputs are saved to:

outputs/match_results.csv
outputs/batch_summary.json

Metrics

Run:

python -m src.metrics

Metrics are saved to:

outputs/metrics.json

Testing

The project includes automated tests for:

Threshold validation

Invalid thresholds

Missing values

Duplicate thresholds

Competency mapping

Match vector generation

Missing student skills

Threshold eligibility

Match decisions

Explainability

Match scores

Run the complete test suite:

pytest -v

Current result:

33 passed

Edge Cases Covered

The implementation handles:

Threshold below L1

Threshold above L100

Negative thresholds

Non-numeric thresholds

Missing thresholds

Missing required columns

Duplicate job-skill definitions

Missing student skills

Failed job thresholds

Partial skill matches

Complete matches

Invalid student IDs in the integration/API layer

Invalid job IDs in the integration/API layer

Output Files

match_results.csv

Contains batch matching results including:

student_id
job_id
match_score
match_score_percent
passed_skills
total_skills
threshold_eligible
decision
match_vector
summary

batch_summary.json

Contains aggregate batch results:

students
jobs
total_combinations
threshold_eligible_matches
no_matches
average_match_score_percent

metrics.json

Contains:

accuracy
precision
recall
false_positive_rate
true_positive
true_negative
false_positive
false_negative

for both the implemented matcher and baseline.

Design Decisions

Strict Threshold Gating

A candidate must satisfy every mandatory job threshold to become threshold-eligible.

This avoids recommending a candidate who has a high average score but fails a mandatory skill requirement.

Explainability First

Every matching decision contains skill-level evidence.

The system does not depend on an unexplained black-box score.

Baseline First

A simple overlap baseline was implemented so that the threshold-based approach can be compared against a simpler matching strategy.

Persisted Results

Batch matching results are persisted as CSV and JSON outputs so downstream matching services can consume them.

Limitations

This task implements deterministic threshold-based matching rather than a learned ranking model.

The current evaluation uses threshold eligibility as the ground-truth rule.

Therefore, the 100% matcher metrics should be interpreted as rule consistency rather than evidence of predictive ML performance on independently labeled hiring outcomes.

Future evaluation should use independently labeled historical or human-reviewed match outcomes.

Future Improvements

Possible future improvements include:

Learning-to-rank models

Semantic job-description embeddings

Vector databases

Approximate nearest-neighbor search

Skill taxonomy expansion

Candidate ranking

Human-reviewed relevance labels

Precision-recall curves

Segment-level evaluation

Bias and fairness auditing

Model drift monitoring

Experiment tracking with MLflow

FastAPI production deployment

Authentication and authorization

Marketplace-scale search optimization

Definition of Done

The Task 22 requirements are satisfied by:

Match vectors generated for sample students and jobs

Job thresholds validated

L1-L100 threshold range enforced

Threshold-to-competency mapping implemented

Match vectors persisted

Threshold eligibility implemented

Explainable matching decisions implemented

Batch matching implemented

1000 student-job combinations evaluated

Baseline implemented

Precision measured

Recall measured

False-positive rate measured

Confusion matrix generated

Edge cases tested

Automated tests implemented

33 tests passing

End-to-end demo implemented

Real-shaped sample data used

Results persisted for downstream integration

Task 22 Verification Summary

The completed implementation demonstrates:

50 Students
20 Jobs
79 Job Threshold Records
1000 Student-Job Combinations

402 Threshold-Eligible Matches
598 No-Match Results

Average Match Score: 93.94%

33 Automated Tests Passed

The system provides a deterministic, explainable and testable foundation for PlaceMux job matching based on verified skill thresholds.

Author

PlaceMux Phase 2 - Industry Immersion

Task 22: Match Vectors & Threshold Validation