// Planned for later implementation. Not deployed.
// Each collection also has MongoDB's default unique _id index.
db.students.createIndex({email:1}, {unique:true});
db.instructors.createIndex({email:1}, {unique:true});
// Operation 13
db.courses.createIndex({instructorIds:1,term:1});
// Operations 14, 2, 12 respectively
db.enrollments.createIndex({studentId:1,courseId:1}, {unique:true});
db.enrollments.createIndex({studentId:1,term:1,status:1});
db.enrollments.createIndex({courseId:1,status:1});
// Operation 3
db.assignments.createIndex({courseId:1,status:1,deadline:1});
// Operations 1, 4, 8 respectively
db.submissions.createIndex({studentId:1,assignmentId:1}, {unique:true});
db.submissions.createIndex({assignmentId:1,"grading.status":1,_id:1});
