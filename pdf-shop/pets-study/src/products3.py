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
ram('ramadan-planner-kids-2027','Ramadan Activity Chart For Kids','Stars, good deeds and fun for the whole month',0.1,[
 pg('My Ramadan',P_boxes([('My name and my Ramadan goals',3),('What I am looking forward to',3),('My helping jobs at home',3),('NOTES',2)]),'My Ramadan'),
 pg('30 Day Star Chart',P_stars(6,7,'Colour a star each day you do it','Goal'),'Stars'),
 pg('Good Deeds Jar',P_table(['Day','My kind deed'],18,[.7,4.8]),'Kind deeds'),
 pg('Helping At Home',P_check('Tick each job when it is done',16,True),'Helping'),
 pg('Eid Countdown',P_boxes([('Days to Eid and what I will wear',3),('Eid cards I will make',3),('Eid wish list',3)]),'Eid')])
ram('ramadan-family-meal-planner-2027','Ramadan Family Meal Planner','Suhoor and iftar plans with shopping list',0.02,[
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
UKD='Unofficial study aid, not affiliated with any government body.'
A('life-in-the-uk-test-tracker','Life In The UK Test Revision Tracker','Chapter checklist, practice scores and test day plan',0.6,'book',[
 pg('Test Plan',P_boxes([('My test date, time and centre',3),('Documents to bring',3),('My revision plan',4),('NOTES',2)]),'Plan'),
 pg('Chapter Checklist',P_check('Tick each chapter when you feel confident',16,True),'Chapters'),
 pg('Practice Test Scores',P_table(['Date','Test','Score /24','Pass 18+','Weak topics'],16,[1,1.2,1,.8,2.2]),'Scores'),
 pg('Key Facts',P_cards(6,['Dates','People','Places','Laws','Values','Other']),'Key facts'),
 pg('Weekly Revision',P_week(DAYS,'Revision this week'),'Weekly'),
 pg('Test Day Checklist',P_check('Tick before you leave home',14,True),'Test day')])
PR['life-in-the-uk-test-tracker']['disc']=UKD
