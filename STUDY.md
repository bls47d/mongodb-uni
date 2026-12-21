# Review the model

Follow each storage decision back to an operation in the workload table.
The scenario is based on university-managed enrollments and instructors.
Scale figures, hard limits and resubmission rules are design assumptions.

## Decisions to understand

1. A course is one semester offering; a new term creates a new document.
2. Enrollment is queried by student and by course, so it is separate.
3. Materials are embedded metadata with a hard limit of 200; files are external.
4. Assignments are separate for course lists and direct access.
5. Submissions are independent records, not arrays inside students or courses.
6. One current submission is allowed per student-assignment pair. Replacement
   checks and increments version and clears the previous grading state.
7. Copied course titles enable the dashboard without a join, but renames must
   update the enrollment copies.
8. Progress is a computed cache. Read it only while no more than 60 seconds old;
   refresh older values before returning counts, or report them unavailable.
9. The roster lookup joins current student profiles instead of copying them.

## Defense questions

- Why does the most frequent operation differ from the most important one?
- What changes if each course needs 10,000 materials?
- How would you retain every submission attempt?
- What happens when two writers use the same submission version?
- Which copies can become stale, and how do you maintain them?
- Why is lookup reasonable for a roster but avoided for the course dashboard?
- Why might Computed provide only a modest gain at 500 progress reads per day?
- What changes if every progress count must be immediately exact?

The AI usage section remains a placeholder until the student reviews and
revises the draft. This guide does not claim the student has defended it.
