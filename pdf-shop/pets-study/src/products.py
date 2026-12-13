from pages import *
def pal(dark,light,paper,tint,line,metal): return dict(dark=dark,light=light,paper=paper,tint=tint,line=line,metal=metal)
PR={}
def add(slug,title,tag,price,palette,pages,ic):
    PR[slug]=dict(slug=slug,title=title,tag=tag,price=price,icon=ic,pages=pages,**palette)
    if any(k in slug.split('-') for k in ('chicken','pet','dog','cat','horse','puppy','rabbit','guinea','hamster','bird','reptile','fish','kitten','foster','litter','senior','pigs')): PR[slug]['disc']='Not veterinary advice.'
DAYS=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
def pg(t,b,s=None): return dict(title=t,short=s or t.split(' & ')[0],body=b)
# ---------- PETS
add('dog-care-log','Dog Care Log','Vet visits, jabs, food and walks in one place','£3.99',
 pal('#1F5F6B','#D8EEF0','#EEF7F7','#E3F1F2','#B9D6D9',0),
 [pg('Dog Profile',P_boxes([('Name, breed, age, colour',2),('Microchip number and vet details',2),('Insurance and emergency contacts',2),('Likes, dislikes and quirks',3),('NOTES',2)]),'Profile'),
  pg('Vet Visits',P_table(['Date','Reason','Vet / clinic','Cost','Next visit'],14,[1.1,2.2,1.8,0.9,1.2]),'Vet visits'),
  pg('Vaccinations & Treatments',P_table(['Date given','Jab / treatment','Brand','Next due'],14,[1.2,2.4,1.6,1.2]),'Jabs'),
  pg('Weight Tracker',P_table(['Date','Weight','Notes'],16,[1.2,1.2,3.6]),'Weight'),
  pg('Food & Feeding',P_boxes([('Food brand and amount',2),('Meal times',2),('Treats and allergies',3),('NOTES',2)]),'Feeding'),
  pg('Weekly Walks',P_week(DAYS),'Walks'),
  pg('Grooming & Care',P_table(['Date','Bath','Nails','Teeth','Brush','Notes'],14,[1,.7,.7,.7,.7,2.4]),'Grooming'),
  pg('Training Log',P_table(['Date','Skill practised','Minutes','How it went'],14,[1,2.4,.9,2.4]),'Training')],'paw')
add('cat-care-log','Cat Care Log','Vet visits, jabs, food and litter tracker','£3.99',
 pal('#7A3E8E','#F0DDF6','#F8F0FB','#F0E3F5','#D9C0E3',1),
 [pg('Cat Profile',P_boxes([('Name, breed, age, colour',2),('Microchip number and vet details',2),('Insurance and emergency contacts',2),('Favourite things',3),('NOTES',2)]),'Profile'),
  pg('Vet Visits',P_table(['Date','Reason','Vet / clinic','Cost','Next visit'],14,[1.1,2.2,1.8,.9,1.2]),'Vet visits'),
  pg('Jabs & Treatments',P_table(['Date given','Jab / flea / worming','Brand','Next due'],14,[1.2,2.4,1.6,1.2]),'Jabs'),
  pg('Weight Tracker',P_table(['Date','Weight','Notes'],16,[1.2,1.2,3.6]),'Weight'),
  pg('Food & Litter',P_table(['Date','Food','Water','Litter','Mood','Notes'],14,[1,.8,.8,.8,.8,2.2]),'Food'),
  pg('Weekly Care',P_week(DAYS),'Weekly'),
  pg('Grooming & Health Notes',P_boxes([('Grooming',3),('Health notes and symptoms to mention to the vet',4),('NOTES',2)]),'Health')],'paw')
add('puppy-first-year','Puppy First Year Planner','Jabs, training and milestones in one place','£4.49',
 pal('#C2571A','#FBE3D2','#FEF4EC','#FBE9DC','#EBC7AE',2),
 [pg('Puppy Profile',P_boxes([('Name, breed, birthday, gotcha day',2),('Breeder / rescue and microchip',2),('Vet and emergency contacts',2),('NOTES',2)]),'Profile'),
  pg('Before Puppy Comes Home',P_check('Shopping and set-up list',14,True),'Set-up'),
  pg('Jabs & Worming',P_table(['Date','What was given','Weight','Next due'],14,[1.2,2.6,1,1.2]),'Jabs'),
  pg('Puppy Milestones',P_table(['Milestone','Date','Notes'],14,[2.6,1.2,3]),'Milestones'),
  pg('Toilet Training',P_table(['Date','Accidents','Dry nights','Notes'],16,[1.2,1,1,3]),'Toilet'),
  pg('Training Skills',P_table(['Skill','Started','Learned','Notes'],14,[2,1,1,3]),'Training'),
  pg('Socialising Checklist',P_check('New things met and heard',16,True),'Socialise'),
  pg('Weekly Log',P_week(DAYS),'Weekly')],'paw')
add('pet-medication-tracker','Pet Medication Tracker','Track every dose and refill','£3.49',
 pal('#2E7D4F','#DDF3E5','#F0FAF3','#E4F4E9','#BCDDC7',1),
 [pg('Pet & Vet Details',P_boxes([('Pet name, age and weight',2),('Vet contact and out-of-hours number',2),('Allergies and conditions',2),('NOTES',2)]),'Details'),
  pg('Medication List',P_table(['Medicine','Dose','How often','Started','Ends'],12,[2.2,1,1.4,1,1]),'Meds'),
  pg('Daily Dose Chart',P_table(['Date','Morning','Midday','Evening','Given by'],20,[1.3,1,1,1,1.3]),'Dose chart'),
  pg('Refill Tracker',P_table(['Medicine','Date ordered','Date collected','Cost'],14,[2.2,1.3,1.3,.9]),'Refills'),
  pg('Side Effects & Questions',P_boxes([('Things I noticed',4),('Questions for the vet',4),('NOTES',2)]),'Questions')],'heart')
add('dog-training-log','Dog Training Log','Track every session and skill','£3.49',
 pal('#2B4C9B','#DCE6FA','#EFF3FC','#E2EAF9','#BFCDEC',1),
 [pg('Dog & Goals',P_boxes([('Dog name and age',2),('Training goals for the next 3 months',4),('Rewards my dog loves',3),('NOTES',2)]),'Goals'),
  pg('Skills Checklist',P_check('Tick when learned',18,True),'Skills'),
  pg('Session Log',P_table(['Date','Skill','Mins','Treats','Score 1-5'],17,[1.1,2.4,.7,.8,1]),'Sessions'),
  pg('Weekly Plan',P_week(DAYS),'Weekly'),
  pg('Problem Behaviour Notes',P_boxes([('What happened',3),('What triggered it',3),('What I will try next',3),('NOTES',2)]),'Behaviour')],'paw')
add('horse-care-log','Horse Owner Care Log','Farrier, worming, vet and feed records','£4.49',
 pal('#6B3E1F','#F1E1D1','#FBF4EC','#F4E8DA','#DBC4AC',2),
 [pg('Horse Profile',P_boxes([('Name, breed, age, height, colour',2),('Passport and microchip numbers',2),('Vet, farrier and dentist contacts',3),('Insurance details',2),('NOTES',2)]),'Profile'),
  pg('Farrier Visits',P_table(['Date','Work done','Cost','Next due'],14,[1.2,2.8,1,1.2]),'Farrier'),
  pg('Worming & Jabs',P_table(['Date','Product / jab','Egg count','Next due'],14,[1.2,2.6,1.1,1.2]),'Worming'),
  pg('Vet & Dentist',P_table(['Date','Reason','Cost','Follow up'],14,[1.2,2.8,1,1.2]),'Vet'),
  pg('Feed Chart',P_table(['Feed','Morning','Evening','Notes'],14,[2.2,1.2,1.2,2.4]),'Feed'),
  pg('Riding Log',P_table(['Date','What we did','Mins','How it went'],16,[1.1,2.5,.7,2.4]),'Riding'),
  pg('Weekly Yard Plan',P_week(DAYS),'Weekly')],'heart')
add('pet-sitter-sheets','Pet Sitter Instructions','Fill in once, hand over with confidence','£3.49',
 pal('#B4366B','#FADDE9','#FDF1F6','#F9E4EE','#E5BDD0',1),
 [pg('About My Pet',P_boxes([('Name, age and what they look like',2),('Personality and habits',3),('Fears and things to avoid',3),('NOTES',2)]),'About'),
  pg('Daily Routine',P_table(['Time','What happens','Amount / notes'],14,[1,3,2.4]),'Routine'),
  pg('Food & Medication',P_boxes([('Food, amounts and where it is kept',3),('Medication and doses',3),('Treats and allergies',2),('NOTES',2)]),'Feeding'),
  pg('House Info',P_boxes([('Wifi, keys, alarm and bins',3),('Where everything is kept',3),('Neighbour and family contacts',2),('NOTES',2)]),'House'),
  pg('Emergency Contacts',P_table(['Who','Name','Phone'],10,[2,2.4,2],rowh=30),'Emergency'),
  pg('Sitter Daily Log',P_table(['Date','Fed','Walked','Meds','Notes'],14,[1.2,.8,.8,.8,3]),'Daily log')],'heart')
# ---------- STUDY
add('gcse-revision-planner','GCSE Revision Planner','Timetable, topic tracker and exam countdown','£3.99',
 pal('#B3261E','#FBDAD7','#FEF0EE','#FBE4E1','#EDBAB5',1),
 [pg('My Exams',P_table(['Subject','Paper','Date','Time','Room'],14,[2.2,1,1.2,.9,.9]),'Exams'),
  pg('Exam Countdown',P_boxes([('12 weeks to go: what I will cover',3),('8 weeks to go',3),('4 weeks to go',3),('Final 2 weeks',3),('NOTES',2)]),'Countdown'),
  pg('Weekly Timetable',P_week(DAYS),'Timetable'),
  pg('Topic Tracker',P_table(['Subject','Topic','Red','Amber','Green'],20,[2,3,.6,.6,.6],rowh=22),'Topics'),
  pg('Past Paper Log',P_table(['Date','Subject','Paper','Mark','Out of','Weak areas'],14,[1,1.6,1,.8,.8,2.2]),'Past papers'),
  pg('Daily Study Plan',P_boxes([('Today I will study',3),('Breaks and rewards',2),('Done today',3),('NOTES',2)]),'Daily'),
  pg('Revision Notes',P_boxes([('Key facts',4),('Things I keep forgetting',4),('NOTES',2)]),'Notes')],'pencil')
add('a-level-revision-planner','A-Level Revision Planner','Plan every subject and beat the deadline','£3.99',
 pal('#3F2B96','#E2DCFA','#F3F0FD','#E8E3FA','#C9C0EC',2),
 [pg('Subjects & Targets',P_table(['Subject','Exam board','Target','Predicted'],10,[2.4,1.4,1,1],rowh=30),'Targets'),
  pg('Exam Dates',P_table(['Subject','Paper','Date','Time'],14,[2.4,1.2,1.2,1]),'Exams'),
  pg('Term Overview',P_month(),'Calendar'),
  pg('Weekly Timetable',P_week(DAYS),'Timetable'),
  pg('Topic Tracker',P_table(['Subject','Topic','Done','Revised','Tested'],20,[2,3,.7,.7,.7],rowh=22),'Topics'),
  pg('Essay & Coursework Tracker',P_table(['Subject','Title','Deadline','Submitted'],14,[1.6,3,1.2,1.1]),'Coursework'),
  pg('Past Paper Log',P_table(['Date','Subject','Paper','Mark','Out of','Weak areas'],14,[1,1.6,1,.8,.8,2.2]),'Past papers')],'book')
add('student-assignment-planner','Student Assignment Planner','Deadlines, lectures and study sessions','£3.99',
 pal('#0B6E8A','#D6EEF5','#EAF7FB','#DDF0F7','#B4D8E4',1),
 [pg('Modules',P_table(['Module','Code','Lecturer','Credits'],10,[2.6,1,1.8,.8],rowh=30),'Modules'),
  pg('Assignment Tracker',P_table(['Module','Task','Set','Due','Done'],16,[1.6,2.4,.9,.9,.7]),'Assignments'),
  pg('Semester Calendar',P_month(),'Calendar'),
  pg('Weekly Planner',P_week(DAYS),'Weekly'),
  pg('Reading List',P_table(['Title','Module','Started','Finished'],16,[3,1.4,1,1]),'Reading'),
  pg('Grades Tracker',P_table(['Module','Task','Weight','Mark','Feedback'],14,[1.6,2,.8,.8,2]),'Grades')],'book')
add('homeschool-planner','Homeschool Planner UK','Weekly plans, subjects and attendance','£4.49',
 pal('#2F7D32','#DDF2DE','#F0FAF0','#E4F4E4','#BFDDBF',2),
 [pg('Our Year',P_boxes([('Child name, age and year group',2),('Goals this year',4),('Curriculum and resources',3),('NOTES',2)]),'Our year'),
  pg('Weekly Plan',P_table(['Subject']+['Mon','Tue','Wed','Thu','Fri'],10,[2,1,1,1,1,1],rowh=36),'Weekly'),
  pg('Subject Tracker',P_table(['Subject','Topic','Start','Finish','Notes'],16,[1.6,2.4,.9,.9,1.6]),'Subjects'),
  pg('Attendance Record',P_table(['Month','Days taught','Trips','Notes'],12,[1.4,1.2,1,3.2]),'Attendance'),
  pg('Reading Log',P_table(['Book','Started','Finished','Rating'],16,[3,1,1,1]),'Reading'),
  pg('Portfolio Record',P_boxes([('Work samples kept',4),('Achievements',4),('NOTES',2)]),'Portfolio')],'book')
add('kids-reading-log','Kids Reading Log','Stars, goals and a book list','£2.99',
 pal('#D2691E','#FBE6D3','#FFF5EB','#FCEBDC','#EBCBAC',0),
 [pg('My Reading Goals',P_boxes([('My name and my goal',2),('Books I want to read',4),('My favourite book so far',3),('NOTES',2)]),'Goals'),
  pg('Book List',P_table(['Title','Author','Date finished','Stars'],16,[3,2,1.3,1]),'Books'),
  pg('Reading Minutes',P_table(['Date','Book','Minutes','Signed'],20,[1.1,2.8,.9,1],rowh=22),'Minutes'),
  pg('Book Review',P_boxes([('Title and author',1),('What happened?',3),('My favourite part',3),('I give it ___ out of 5 stars',2)]),'Review'),
  pg('New Words',P_table(['Word','What it means','Page'],16,[1.8,3.4,.8]),'Words')],'star')
add('times-tables-tracker','Times Tables Practice Tracker','Learn every table, tick it off, win stars','£2.99',
 pal('#1565C0','#D9E8FB','#EDF4FD','#DFEBFA','#B8CFEE',1),
 [pg('Table Checklist',P_check('Tick each table when you know it',12,True),'Checklist'),
  pg('Practice Log',P_table(['Date','Table','Score /12','Time'],20,[1.2,1.2,1,1],rowh=22),'Practice'),
  pg('Wrong Answers',P_table(['Sum','My answer','Right answer'],16,[2,1.6,1.6]),'Mistakes'),
  pg('Weekly Challenge',P_week(DAYS[:5]),'Challenge')],'star')
