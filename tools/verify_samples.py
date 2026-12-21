"""Offline fixture checks; not a MongoDB execution or performance test."""
import json
from datetime import datetime
from pathlib import Path
root = Path(__file__).resolve().parents[1]
names = ('students', 'instructors', 'courses', 'enrollments', 'assignments', 'submissions')
docs = {n: json.loads((root/'data/samples'/f'{n}.json').read_text()) for n in names}
required = {
 'students': {'_id','name','email','groupCode'},
 'instructors': {'_id','name','email','department'},
 'courses': {'_id','code','title','term','instructorIds','materials'},
 'enrollments': {'_id','studentId','courseId','term','status','enrolledAt','courseSummary'},
 'assignments': {'_id','courseId','title','instructions','deadline','status','stats'},
 'submissions': {'_id','studentId','assignmentId','fileUrl','submittedAt','version','grading'}
}
def check_dates(v):
 if isinstance(v,dict):
  if '$date' in v:
   assert set(v)=={'$date'}
   datetime.fromisoformat(v['$date'].replace('Z','+00:00'))
  else:
   for item in v.values():check_dates(item)
 elif isinstance(v,list):
  for item in v:check_dates(item)
for n,d in docs.items():
 assert required[n]<=d.keys(),n
 assert isinstance(d['_id'],str) and 0<len(d['_id'])<=64
 check_dates(d)
s,i,c,e,a,sub=(docs[n] for n in names)
assert 1<=len(c['instructorIds'])<=3
assert c['instructorIds']==[i['_id']]
assert len(c['materials'])<=200
assert len({m['_id'] for m in c['materials']})==len(c['materials'])
for m in c['materials']:
 assert {'_id','title','fileUrl','publishedAt'}<=m.keys()
 assert len(json.dumps(m).encode())<1024
assert e['studentId']==s['_id']==sub['studentId']
assert e['courseId']==c['_id']==a['courseId']
assert e['term']==c['term']
assert e['courseSummary']=={k:c[k] for k in ('code','title')}
assert e['status'] in ('active','completed','withdrawn')
assert a['status'] in ('draft','published','closed')
assert sub['assignmentId']==a['_id']
assert type(sub['version']) is int and sub['version']>=1
assert sub['submittedAt']['$date']<=a['deadline']['$date']
st=a['stats']
assert all(type(st[k]) is int for k in ('expected','submitted','graded'))
assert 0<=st['graded']<=st['submitted']<=st['expected']
g=sub['grading']
assert g['status'] in ('ungraded','graded') and type(g['published']) is bool
if g['status']=='ungraded':assert g['score'] is None and not g['published']
else:assert type(g['score']) is int and 0<=g['score']<=100
print('PASS: six JSON fixtures, fields, references, date wrappers and selected bounds.')
print('Queries and latency have not been tested on a MongoDB server.')
