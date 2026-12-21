// mongosh examples. Not executed on a MongoDB server.
// The first query changes the supplied submission. Use a disposable fixture.
// The service enforces permissions and validates parent records and deadlines.

db.submissions.updateOne(
  {_id: "sub-001", studentId: "stu-001",
   assignmentId: "asg-003", version: 1},
  {$set: {
     fileUrl: "https://files.example.edu/submissions/a3-v2.pdf",
     submittedAt: new Date("2026-09-25T17:10:00Z"),
     grading: {status: "ungraded", score: null,
               feedback: "", published: false}
   }, $inc: {version: 1}},
  {writeConcern: {w: "majority", j: true}}
);

db.enrollments.find(
  {studentId: "stu-001", term: "2026-Fall", status: "active"},
  {_id: 0, courseId: 1, courseSummary: 1}
);

db.assignments.find(
  {courseId: "crs-adb-2026f-01", status: "published"},
  {title: 1, deadline: 1}
).sort({deadline: 1});

db.enrollments.aggregate([
  {$match: {courseId: "crs-adb-2026f-01", status: "active"}},
  {$lookup: {from: "students", localField: "studentId",
             foreignField: "_id", as: "student"}},
  {$unwind: "$student"},
  {$project: {_id: 0, "student.name": 1, "student.groupCode": 1}}
]);
