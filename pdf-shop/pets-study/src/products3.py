from products2 import *
RD='Dates approximate; Ramadan depends on moon sighting.'
def ram(slug,title,tag,h,pages,disc=RD):
    A(slug,title,tag,h,'star',pages); PR[slug]['disc']=disc
ram('ramadan-planner-student-2027','Ramadan 2027 Planner For Students','Study, worship and rest plans for exam season',0.5,[
 pg('Ramadan Goals',P_boxes([('My goals this Ramadan',4),('My study goals around fasting',3),('Who I will help or thank',2),('NOTES',2)]),'Goals'),
 pg('Study Timetable',P_table(['Time','Subject','Task','Done'],14,[1.2,1.6,2.6,.7]),'Study'),
 pg('Daily Routine',P_table(['Day','Suhoor','Study blocks','Rest','Iftar'],15,[.7,1.1,2.2,1.1,1.1]),'Routine'),
 pg('30 Day Tracker',P_month(30),'30 days'),
 pg('Good Deeds',P_table(['Day','Good deed','Dua / reflection'],16,[.7,2.4,2.4]),'Deeds'),
 pg('Exam Countdown',P_boxes([('Exam dates and subjects',4),('Revision plan by week',4),('NOTES',2)]),'Exams'),
 pg('Eid Plans',P_boxes([('Eid day plans',3),('Gifts and cards list',3),('Thank you notes',2),('NOTES',2)]),'Eid')])
ram('ramadan-planner-kids-2027','Ramadan Activity Chart For Kids','Stars, good deeds and fun for the whole month',0.83,[
 pg('My Ramadan',P_boxes([('My name and my Ramadan goals',3),('What I am looking forward to',3),('My helping jobs at home',3),('NOTES',2)]),'My Ramadan'),
 pg('30 Day Star Chart',P_stars(6,7,'Colour a star each day you do it','Goal'),'Stars'),
 pg('Good Deeds Jar',P_table(['Day','My kind deed'],18,[.7,4.8]),'Kind deeds'),
 pg('Helping At Home',P_check('Tick each job when it is done',16,True),'Helping'),
 pg('Eid Countdown',P_boxes([('Days to Eid and what I will wear',3),('Eid cards I will make',3),('Eid wish list',3)]),'Eid')])
ram('ramadan-family-meal-planner-2027','Ramadan Family Meal Planner','Suhoor and iftar plans with shopping list',0.35,[
 pg('Meal Plan',P_table(['Day','Suhoor','Iftar','Notes'],16,[.7,1.8,2,1.6]),'Meals'),
 pg('Weekly Menu',P_week(DAYS,'Iftar this week'),'Weekly'),
 pg('Shopping List',P_check('Tick as you buy',18,True),'Shopping'),
 pg('Iftar Invitations',P_table(['Date','Host','Guests','Dish to bring'],14,[1,1.6,1.4,2]),'Invites'),
 pg('Eid Feast',P_boxes([('Eid menu',4),('Shopping and prep',4),('NOTES',2)]),'Eid')])
ram('ramadan-quran-habit-tracker-2027','Ramadan Habit And Reflection Tracker','30 days of habits, reflections and gratitude',0.38,[
 pg('My Intentions',P_boxes([('My intentions this Ramadan',4),('Habits I want to build',4),('NOTES',2)]),'Intentions'),
 pg('Habit Tracker',P_stars(8,7,'Colour a star each day you do it','Habit'),'Habits'),
 pg('Daily Reflection',P_table(['Day','Today I am grateful for','What I learned'],18,[.7,2.4,2.4]),'Reflect'),
 pg('30 Day Overview',P_month(30),'30 days'),
 pg('Reading Log',P_table(['Date','What I read','Pages','Thoughts'],16,[1,2,.7,2],),'Reading')])
UKD='Unofficial study aid. Not government affiliated.'
A('life-in-the-uk-test-tracker','Life In The UK Test Revision Tracker','Chapter checklist, practice scores and test day plan',0.6,'book',[
 pg('Test Plan',P_boxes([('My test date, time and centre',3),('Documents to bring',3),('My revision plan',4),('NOTES',2)]),'Plan'),
 pg('Chapter Checklist',P_check('Tick each chapter when you feel confident',16,True),'Chapters'),
 pg('Practice Test Scores',P_table(['Date','Test','Score /24','Pass 18+','Weak topics'],16,[1,1.2,1,.8,2.2]),'Scores'),
 pg('Key Facts',P_cards(6,['Dates','People','Places','Laws','Values','Other']),'Key facts'),
 pg('Weekly Revision',P_week(DAYS,'Revision this week'),'Weekly'),
 pg('Test Day Checklist',P_check('Tick before you leave home',14,True),'Test day')])
PR['life-in-the-uk-test-tracker']['disc']=UKD
A('gcse-revision-timetable','GCSE Revision Timetable','Weekly timetable, subject tracker and exam countdown',0.72,'pencil',[
 pg('Exam Dates',P_table(['Subject','Paper','Date','Time','Done'],16,[1.6,1.2,1.1,.9,.7]),'Exams'),
 pg('Weekly Timetable',P_table(['Time','Mon','Tue','Wed','Thu','Fri'],14,[1,1,1,1,1,1]),'Weekly'),
 pg('Weekend Timetable',P_table(['Time','Saturday','Sunday'],14,[1,2,2]),'Weekend'),
 pg('Subject Tracker',P_table(['Subject','Topic','Red','Amber','Green'],18,[1.6,2.4,.6,.7,.7]),'Subjects'),
 pg('Past Paper Log',P_table(['Date','Subject','Paper','Mark','Next step'],16,[1,1.4,1,.8,2]),'Papers'),
 pg('Exam Week Planner',P_week(DAYS,'Exam week'),'Exam week')])
A('audiobook-listening-tracker','Audiobook Listening Tracker','Log every listen, rate it and plan your next one',0.88,'book',[
 pg('Audiobook Log',P_table(['Title','Author','Narrator','Hours','Rating'],18,[2,1.5,1.3,.7,.8]),'Log'),
 pg('Want To Listen',P_table(['Title','Author','Why I want it','Source'],18,[2,1.5,2,1]),'Wishlist'),
 pg('Monthly Listening',P_table(['Month','Books finished','Hours','Favourite'],12,[1.4,1.2,.9,2.2]),'Monthly'),
 pg('Reading Challenge',P_stars(8,7,'Colour a star for each session or chapter','Book'),'Challenge'),
 pg('Favourites & Quotes',P_boxes([('My favourite audiobooks this year',4),('Narrators I love',3),('Lines I want to remember',4)]),'Favourites'),
 pg('Credits & Subscriptions',P_table(['Month','Service','Credits used','Cost'],12,[1.2,1.6,1.2,1]),'Credits')])
A('pet-first-aid-kit-emergency-planner','Pet First Aid Kit And Emergency Planner','Kit checklist, emergency contacts and incident log',0.55,'paw',[
 pg('Emergency Contacts',P_boxes([('My vet: name, phone, address',3),('Out of hours / emergency vet',3),('Poison helpline and insurer details',3),('Trusted person who can help',2)]),'Contacts'),
 pg('Pet Info Sheet',P_boxes([('Pet name, age, breed, microchip number',3),('Known allergies, conditions and current medication',4),('Food, routine and behaviour notes',3),('NOTES',2)]),'Pet info'),
 pg('First Aid Kit Checklist',P_checklist('Tick each item when it is in your kit and add your own',['Vet contact card','Gauze swabs and bandage rolls','Self-adhesive bandage','Blunt-ended scissors','Tweezers','Digital thermometer (pet safe)','Saline solution','Disposable gloves','Towel or blanket','Torch','Pet carrier or lead','Your pet\'s regular medication','Photo and microchip number','Water bowl and treats'],3),'Kit'),
 pg('Kit Check Log',P_table(['Date checked','Items to replace','Expiry','Done'],14,[1.2,2.4,1.1,.7]),'Kit log'),
 pg('Incident Log',P_table(['Date','What happened','Vet called?','Outcome'],14,[1,2.4,1,1.4],intro='Not veterinary advice. In an emergency call a vet.'),'Incidents'),
 pg('Travel Emergency Plan',P_boxes([('Nearest vet at my destination',3),('What to pack for my pet',4),('NOTES',2)]),'Travel')])
PR['pet-first-aid-kit-emergency-planner']['hue_fix']=1
PR['pet-first-aid-kit-emergency-planner']['disc']='Not veterinary advice. In an emergency call a vet.'
A('dog-vaccination-record-uk','Dog Vaccination And Vet Record','Jabs, worming, flea treatment and vet visits in one record',0.6,'paw',[
 prof('Dog','Breed, colour, microchip number'),
 log('Vaccinations',['Date','Vaccine','Vet','Next due'],[1.1,2.2,1.6,1.2],14,'Jabs'),
 log('Worming & Flea Treatment',['Date','Product','Weight','Next due'],[1.1,2.2,.9,1.2],14,'Worming'),
 log('Vet Visits',['Date','Reason','Vet','Cost'],[1.1,2.4,1.6,.9],14,'Vet visits'),
 log('Weight Record',['Date','Weight','Notes'],[1.2,1,3.2],16,'Weight')])
A('cat-vaccination-record-uk','Cat Vaccination And Vet Record','Jabs, worming, flea treatment and vet visits in one record',0.78,'paw',[
 prof('Cat','Breed, colour, microchip number'),
 log('Vaccinations',['Date','Vaccine','Vet','Next due'],[1.1,2.2,1.6,1.2],14,'Jabs'),
 log('Worming & Flea Treatment',['Date','Product','Weight','Next due'],[1.1,2.2,.9,1.2],14,'Worming'),
 log('Vet Visits',['Date','Reason','Vet','Cost'],[1.1,2.4,1.6,.9],14,'Vet visits'),
 log('Weight Record',['Date','Weight','Notes'],[1.2,1,3.2],16,'Weight')])
A('puppy-socialisation-checklist','Puppy Socialisation Checklist','Tick off new people, places, sounds and surfaces',0.35,'paw',[
 pg('New People',P_checklist('Tick when your puppy has met them calmly',['Children','Adults with hats','People in uniform','Visitors at the door','Friendly dogs','Calm older dogs','Person with a pushchair','Person with a walking aid'],4),'People'),
 pg('New Places',P_checklist('Tick when your puppy has visited',['Pet shop','Park','Cafe with outdoor seating','Vet waiting room','Car journey','Busy pavement','Friend\'s house','Woods or fields'],4),'Places'),
 pg('Sounds & Surfaces',P_checklist('Tick when your puppy is relaxed',['Hoover','Doorbell','Traffic','Thunder recording','Hairdryer','Tiles','Grass','Gravel','Stairs'],4),'Sounds'),
 log('Training Notes',['Date','What we practised','How it went'],[1.1,2.4,2.4],16,'Notes')])
A('kids-screen-time-chart','Kids Screen Time Chart','Weekly screen time and offline activity tracker',0.55,'clock',[
 pg('Screen Time Rules',P_boxes([('Our family screen time rules',4),('Offline activities we love',4),('NOTES',2)]),'Rules'),
 pg('Weekly Tracker',P_table(['Day','Screen time','Offline fun','Star'],10,[1.2,1.3,2.4,.7]),'Weekly'),
 pg('Offline Activity Stars',P_stars(8,7,'Colour a star for each offline activity','Activity'),'Stars'),
 pg('Weekend Plans',P_week(['Saturday','Sunday'],'Weekend plans'),'Weekend')])
A('kids-sleep-bedtime-chart','Kids Bedtime And Sleep Chart','Bedtime routine and sleep star chart',0.7,'star',[
 pg('Bedtime Routine',P_check('Tick each step',12,True),'Routine'),
 pg('Sleep Chart',P_table(['Day','Bedtime','Wake up','Stayed in bed','Star'],10,[1.2,1,1,1.2,.7]),'Sleep'),
 pg('Good Sleeper Stars',P_stars(6,7,'Colour a star each night','Week'),'Stars')])
A('kids-summer-holiday-planner','Kids Summer Holiday Planner','Activities, days out and a fun bucket list',0.15,'star',[
 pg('Summer Bucket List',P_check('Tick each when done',16,True),'Bucket list'),
 pg('Week By Week',P_table(['Week','Plans','Where','Cost'],12,[1,2.4,1.6,.8]),'Weeks'),
 pg('Days Out Ideas',P_boxes([('Free days out near us',4),('Rainy day ideas',4),('NOTES',2)]),'Ideas'),
 pg('Holiday Diary',P_table(['Date','What we did','Best bit'],14,[1.1,2.8,1.6]),'Diary')])
A('kids-birthday-party-planner','Kids Birthday Party Planner','Guest list, budget, food and party day schedule',0.9,'star',[
 pg('Party Details',P_boxes([('Date, time, venue and theme',3),('Invitations sent and RSVPs',4),('Party bag ideas',3)]),'Details'),
 pg('Guest List',P_table(['Name','Parent phone','RSVP','Allergies'],16,[1.8,1.4,.7,1.4]),'Guests'),
 pg('Budget',P_table(['Item','Planned','Actual'],14,[2.6,1,1]),'Budget'),
 pg('Party Checklist',P_check('Tick before the day',16,True),'Checklist'),
 pg('Day Schedule',P_table(['Time','Activity','Who'],14,[1,2.8,1.4]),'Schedule')])
A('school-uniform-and-kit-checklist','Back To School Checklist And Planner','Uniform, kit, supplies and first-week plans',0.47,'pencil',[
 pg('Uniform & Kit',P_checklist('Tick when bought and named',['School shirts','Trousers or skirt','Jumper or cardigan','Shoes','PE kit','Coat','Bag','Water bottle','Lunch box'],5),'Uniform'),
 pg('Supplies',P_checklist('Tick when packed',['Pencil case','Pens and pencils','Ruler','Calculator','Glue stick','Exercise books','Scissors','Highlighters'],5),'Supplies'),
 pg('First Week Plan',P_week(DAYS[:5],'First week'),'First week'),
 pg('Term Dates & Notes',P_table(['Date','Event','Reminder'],14,[1.1,2.8,1.6]),'Dates')])
