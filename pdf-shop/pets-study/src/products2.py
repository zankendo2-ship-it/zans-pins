from products import *
import colorsys
def hue(h,s=0.55,vd=0.36):
    def hx(r,g,b): return '#%02x%02x%02x'%(int(r*255),int(g*255),int(b*255))
    return dict(dark=hx(*colorsys.hls_to_rgb(h,0.28,s)),light=hx(*colorsys.hls_to_rgb(h,0.88,0.6)),paper=hx(*colorsys.hls_to_rgb(h,0.96,0.7)),tint=hx(*colorsys.hls_to_rgb(h,0.92,0.6)),line=hx(*colorsys.hls_to_rgb(h,0.78,0.4)),metal=0)
n=[0]
def A(slug,title,tag,h,ic,pages):
    p=hue(h); n[0]+=1; p['metal']=n[0]%3
    add(slug,title,tag,'£3.99',p,pages,ic)
D5=DAYS
def prof(ttl,extra): return pg(ttl+' Profile',P_boxes([('Name, age and key details',2),(extra,3),('Vet / contacts',2),('NOTES',2)]),'Profile')
def log(t,heads,w,rows=16,short=None): return pg(t,P_table(heads,rows,w),short or t.split(' ')[0])
def week(t='Weekly Plan'): return pg(t,P_week(D5 if False else DAYS),'Weekly')
# ---- PETS
for slug,name,tag,h in [('rabbit-care-log','Rabbit Care Log','Vet, diet and hutch cleaning tracker',0.97),('guinea-pig-care-log','Guinea Pig Care Log','Weight, food and cage clean tracker',0.78),('hamster-care-log','Hamster Care Log','Feeding, cage clean and health notes',0.62),('senior-dog-care-log','Senior Dog Care Log','Comfort, medication and mobility notes',0.75),('kitten-first-year','Kitten First Year Planner','Jabs, litter training and milestones',0.85)]:
    kind=name.split(' Care')[0].split(' First')[0].split(' Tank')[0]
    A(slug,name,tag,h,'paw',[prof(kind,'Food, habitat and favourite things'),
      log('Vet Visits',['Date','Reason','Vet','Cost','Next visit'],[1.1,2.2,1.6,.9,1.2],14,'Vet'),
      log('Weight & Health',['Date','Weight','Eating','Mood','Notes'],[1.1,1,1,1,2.6],16,'Health'),
      log('Food & Water',['Date','Food given','Amount','Fresh water','Notes'],[1.1,2,1,1,2],16,'Food'),
      log('Cleaning Schedule',['Date','Cleaned','Bedding','Water','Notes'],[1.1,1.2,1,1,2.6],16,'Cleaning'),
      week('Weekly Care')])
A('pet-expenses-tracker','Pet Expenses Tracker','Food, vet and insurance costs in one place',0.45,'heart',[
  pg('Monthly Budget',P_boxes([('Pet name and monthly budget',2),('Fixed costs: food, insurance, litter',4),('Extras: toys, treats, grooming',3),('NOTES',2)]),'Budget'),
  log('Expense Log',['Date','What for','Shop','Amount'],[1.1,2.4,1.8,1],20,'Expenses'),
  log('Vet Costs',['Date','Treatment','Cost','Claimed'],[1.1,2.6,1,1],16,'Vet costs'),
  log('Yearly Summary',['Month','Food','Vet','Other','Total'],[1.4,1,1,1,1],12,'Summary')])
A('dog-walker-business-log','Dog Walker Business Log','Clients, walks, payments and keys',0.58,'paw',[
  log('Client List',['Client','Dog','Address','Phone','Key?'],[1.5,1.2,2,1.3,.6],14,'Clients'),
  log('Walk Schedule',['Day','Time','Dog','Pick-up','Notes'],[1,.8,1.4,1.6,2],16,'Schedule'),
  log('Payments Received',['Date','Client','Walks','Paid','Method'],[1.1,1.8,.8,.9,1],16,'Payments'),
  log('Expenses',['Date','What for','Amount'],[1.1,3,1],16,'Expenses'),
  week('Weekly Walks')])
A('dog-breeder-litter-record','Litter Record Book','Puppy weights, jabs and buyer details',0.95,'paw',[
  pg('Litter Details',P_boxes([('Dam and sire',3),('Birth date and number of puppies',2),('Vet and contacts',2),('NOTES',2)]),'Litter'),
  log('Puppy Weights',['Puppy','Birth','Day 7','Day 14','Day 21','Day 28'],[1.4,1,1,1,1,1],12,'Weights'),
  log('Worming & Jabs',['Puppy','Date','Treatment','Next due'],[1.4,1,2.4,1.2],14,'Health'),
  log('Buyer Records',['Puppy','Buyer','Phone','Date','Paid'],[1.2,1.8,1.4,1,.8],12,'Buyers')])
A('foster-rescue-pet-log','Foster Pet Log','Daily care notes for rescue and foster pets',0.02,'heart',[
  prof('Foster Pet','Background and behaviour'),
  log('Daily Notes',['Date','Fed','Walked','Behaviour','Notes'],[1.1,.8,.8,1.6,2.4],16,'Daily'),
  log('Vet & Meds',['Date','What','Vet','Next due'],[1.1,2.4,1.6,1.2],14,'Vet'),
  pg('Adoption Notes',P_boxes([('Ideal home',3),('Adopter details',3),('NOTES',2)]),'Adoption')])
A('bird-care-log','Bird Care Log','Feeding, cage cleaning and vet records',0.50,'heart',[
  prof('Bird','Species, diet and favourite toys'),
  log('Vet Visits',['Date','Reason','Vet','Cost','Next visit'],[1.1,2.2,1.6,.9,1.2],14,'Vet'),
  log('Weight Tracker',['Date','Weight (g)','Eating','Notes'],[1.1,1,1,3],16,'Weight'),
  log('Food & Fresh Water',['Date','Seed / pellets','Fresh food','Water changed','Notes'],[1.1,1.4,1.4,1.2,1.8],16,'Food'),
  log('Cage Cleaning',['Date','Cage floor','Perches','Toys','Notes'],[1.1,1,1,1,2.6],16,'Cleaning'),
  week('Weekly Care')])
A('reptile-care-log','Reptile Care Log','Temperature, feeding and shedding tracker',0.30,'heart',[
  prof('Reptile','Species, enclosure and diet'),
  log('Temperature & Humidity',['Date','Warm end','Cool end','Humidity','Notes'],[1.1,1,1,1,2.6],18,'Temps'),
  log('Feeding Record',['Date','Food','Amount','Eaten?','Notes'],[1.1,2,1,.9,2],16,'Feeding'),
  log('Shedding Log',['Date','Shed whole?','Notes'],[1.2,1.4,3.6],14,'Shedding'),
  log('Weight & Handling',['Date','Weight','Handled','Mood','Notes'],[1.1,1,1,1,2.6],16,'Handling'),
  log('Vet Visits',['Date','Reason','Vet','Cost','Next visit'],[1.1,2.2,1.6,.9,1.2],14,'Vet')])
A('fish-tank-log','Fish Tank Maintenance Log','Water tests, changes and feeding',0.55,'heart',[
  pg('Tank Details',P_boxes([('Tank size, set-up date and type',2),('Fish and plants',4),('Equipment: filter, heater, light',3),('NOTES',2)]),'Tank'),
  log('Water Tests',['Date','pH','Ammonia','Nitrite','Nitrate','Temp'],[1.1,.8,1,1,1,.8],18,'Tests'),
  log('Water Changes',['Date','Amount','Filter cleaned','Notes'],[1.1,1,1.4,3],18,'Changes'),
  log('Feeding Record',['Date','Food','Amount','Notes'],[1.1,2,1,3],18,'Feeding'),
  log('New Fish & Losses',['Date','Fish','Added / lost','Notes'],[1.1,2,1.2,2.8],14,'Fish'),
  week('Weekly Checklist')])
# ---- STUDY
A('year-6-sats-revision-planner','Year 6 SATs Revision Planner','Maths, reading and SPaG practice tracker',0.58,'pencil',[
  log('Test Dates',['Paper','Date','Time','Done'],[2.4,1.2,1,.8],8,'Tests'),
  log('Topic Tracker',['Subject','Topic','Red','Amber','Green'],[1.6,3,.6,.6,.6],22,'Topics'),
  log('Practice Scores',['Date','Paper','Mark','Out of'],[1.2,2.6,.9,.9],18,'Scores'),
  week('Weekly Practice')])
A('11-plus-revision-planner','11 Plus Revision Planner','Verbal, non-verbal, maths and English',0.72,'pencil',[
  log('Exam Dates',['School / paper','Date','Time','Place'],[2.4,1.2,1,1.4],8,'Exams'),
  log('Topic Tracker',['Area','Topic','Learned','Practised','Secure'],[1.6,3,.8,.8,.8],22,'Topics'),
  log('Practice Papers',['Date','Paper','Mark','Out of','Time'],[1.2,2.2,.8,.8,.8],18,'Papers'),
  week('Weekly Plan')])
A('phonics-tracker','Phonics Practice Tracker','Sounds, blends and tricky words',0.48,'book',[
  pg('Sounds I Know',P_check('Tick each sound when secure',18,True),'Sounds'),
  log('Practice Log',['Date','Sound / word','Minutes','Notes'],[1.1,2.2,.9,2.4],18,'Practice'),
  log('Tricky Words',['Word','Date learned','Secure'],[2.4,1.4,1],20,'Words')])
A('spelling-test-log','Spelling Test Log','Weekly words, scores and corrections',0.4,'pencil',[
  log('Weekly Words',['Week','Word list','Score','Date'],[.8,3.4,.9,1.1],16,'Words'),
  log('Words To Practise',['Word','Try 1','Try 2','Try 3'],[2,1.4,1.4,1.4],20,'Practise'),
  log('Score Tracker',['Week','Score','Out of','Notes'],[1,1,1,3],18,'Scores')])
A('piano-practice-log','Music Practice Log','Minutes, pieces and teacher notes',0.82,'star',[
  log('Weekly Practice',['Day','Piece','Minutes','Signed'],[1.2,2.8,.9,1],14,'Practice'),
  log('Pieces Learned',['Piece','Started','Finished','Teacher note'],[2.2,1,1,2.4],16,'Pieces'),
  log('Lesson Notes',['Date','What we covered','Homework'],[1.1,2.8,2.4],14,'Lessons'),
  pg('Practice Rewards',P_stars(6,7,'Colour a star each day you practise','Week'),'Rewards')])
A('dissertation-planner','Dissertation Planner','Milestones, sources and word count',0.66,'book',[
  pg('Project Overview',P_boxes([('Title and research question',3),('Supervisor and deadlines',2),('Methods',3),('NOTES',2)]),'Overview'),
  log('Milestones',['Milestone','Due','Done','Notes'],[3,1.2,.8,2],16,'Milestones'),
  log('Sources',['Author / title','Year','Used in','Notes'],[3,.8,1.2,2],18,'Sources'),
  log('Word Count Log',['Date','Section','Words','Total'],[1.1,2.4,1,1],18,'Words'),
  week('Weekly Writing Plan')])
A('nursing-placement-log','Nursing Placement Log','Hours, skills and reflection notes',0.88,'heart',[
  pg('Placement Details',P_boxes([('Ward / setting and dates',2),('Mentor and contact',2),('Learning goals',4),('NOTES',2)]),'Placement'),
  log('Hours Log',['Date','Start','End','Hours','Signed'],[1.2,.8,.8,.8,1.4],18,'Hours'),
  log('Skills Checklist',['Skill','Observed','Practised','Signed off'],[3,1,1,1.2],18,'Skills'),
  pg('Reflection Notes',P_boxes([('What happened',3),('What I learned',3),('What I will do next time',3),('NOTES',2)]),'Reflect')])
A('driving-theory-test-planner','Driving Theory Test Planner','Topics, mock scores and test day list',0.06,'clock',[
  log('Test Details',['Item','Details'],[1.6,3.4],8,'Details'),
  log('Topic Tracker',['Topic','Read','Quizzed','Confident'],[3,1,1,1],22,'Topics'),
  log('Mock Test Scores',['Date','Score','Out of 50','Weak topics'],[1.1,1,1,2.8],18,'Mocks'),
  pg('Test Day Checklist',P_check('Tick before you leave home',14,True),'Test day')])
A('language-learning-tracker','Language Learning Tracker','Vocab, practice minutes and goals',0.35,'book',[
  pg('My Language Goals',P_boxes([('Language and why I am learning it',3),('Goals for 3 months',3),('Resources I use',3),('NOTES',2)]),'Goals'),
  log('Vocabulary List',['Word','Meaning','Example','Learned'],[1.6,1.8,2.2,.8],18,'Vocab'),
  log('Practice Log',['Date','What I did','Minutes','Notes'],[1.1,2.8,.9,2],18,'Practice'),
  pg('Streak Chart',P_stars(6,7,'Colour a star each day you practise','Week'),'Streak')])
A('homework-planner-kids','Kids Homework Planner','Subjects, deadlines and ticks',0.60,'pencil',[
  log('Weekly Homework',['Subject','Task','Set','Due','Done'],[1.6,2.6,.9,.9,.7],14,'Homework'),
  log('Test Reminders',['Subject','Test','Date','Revised'],[1.6,2.6,1.1,.9],12,'Tests'),
  week('Weekly Plan'),
  pg('Reward Chart',P_stars(6,7,'Colour a star for each day done','Week'),'Rewards')])
A('study-habit-tracker','Study Habit Tracker','Focus sessions, breaks and wins',0.5,'clock',[
  log('Focus Sessions',['Date','Subject','Start','Minutes','Focus 1-5'],[1.1,1.8,.8,.8,1],20,'Sessions'),
  pg('Habit Streaks',P_stars(8,7,'Colour a star each day you do it','Habit'),'Habits'),
  pg('Weekly Review',P_boxes([('What went well',3),('What got in the way',3),('One thing to change',2),('NOTES',2)]),'Review')])
# ---- KIDS CHARTS
A('chore-chart-kids','Kids Chore Chart','Weekly jobs and star rewards',0.88,'star',[
  log('Weekly Chores',['Job','Mon','Tue','Wed','Thu','Fri','Sat','Sun'],[2,.8,.8,.8,.8,.8,.8,.8],14,'Chores'),
  pg('Star Chart',P_stars(8,7,'Colour a star for each job done','Job'),'Stars'),
  pg('Reward Ideas',P_boxes([('Rewards I am working towards',4),('Special treat list',4),('NOTES',2)]),'Rewards')])
A('behaviour-reward-chart','Behaviour Reward Chart','Little steps, big stars',0.92,'star',[
  pg('Goals',P_boxes([('My goal this week',3),('How I will do it',3),('My reward',2),('NOTES',2)]),'Goals'),
  pg('Star Chart',P_stars(6,7,'Colour a star each time','Goal'),'Stars'),
  pg('Star Chart 2',P_stars(6,7,'Colour a star each time','Goal'),'Stars 2')])
A('potty-training-chart','Potty Training Chart','Stickers, dry days and progress notes',0.40,'star',[
  pg('Sticker Chart',P_stars(8,7,'Colour a star each time you use the potty','Day'),'Stickers'),
  log('Daily Record',['Date','Dry','Potty','Accident','Notes'],[1.1,.8,.8,.9,2.6],20,'Record'),
  pg('Notes',P_boxes([('What is working',4),('What is hard',4),('NOTES',2)]),'Notes')])
A('morning-routine-chart','Morning And Bedtime Routine Chart','Tick off each step, every day',0.27,'clock',[
  pg('Morning Routine',P_check('Tick each step',12,True),'Morning'),
  pg('Bedtime Routine',P_check('Tick each step',12,True),'Bedtime'),
  log('Weekly Tracker',['Step','Mon','Tue','Wed','Thu','Fri','Sat','Sun'],[2,.8,.8,.8,.8,.8,.8,.8],14,'Tracker')])

PR['nursing-placement-log']['disc']='Not professional or clinical advice.'
