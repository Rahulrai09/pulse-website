L_HB1 = 'https://litfl.com/first-degree-heart-block-ecg-library/'
L_MOB1 = 'https://litfl.com/av-block-2nd-degree-mobitz-i-wenckebach-phenomenon/'
L_MOB2 = 'https://litfl.com/av-block-2nd-degree-mobitz-ii-hay-block/'
L_CHB = 'https://litfl.com/av-block-3rd-degree-complete-heart-block/'
L_NSR = 'https://litfl.com/normal-sinus-rhythm-ecg-library/'
L_SB = 'https://litfl.com/sinus-bradycardia-ecg-library/'
L_SA = 'https://litfl.com/sinus-arrhythmia-ecg-library/'
L_SND = 'https://litfl.com/sinus-node-dysfunction-sick-sinus-syndrome/'
OUH = 'https://www.ouh.nhs.uk/oce/services/wheelchair-service/types/'
SENSE = 'https://www.sense.org.uk/?p=35673'
BRC = 'https://www.redcross.org.uk/get-help/hire-a-wheelchair/using-your-wheelchair'
PM = 'https://pulsemotion.in/'

ECG12 = A('/critical-care/12-channel-ecg-machine/', 'Pulse 12-channel ECG machine')
ECG3 = A('/critical-care/3-channel-ecg-machine/', '3-channel ECG machine')
MON5 = A('/critical-care/5-para-patient-monitor/', '5-para patient monitor')
DISC = 'This guide is general information for learning, not medical advice. ECGs must be interpreted by a qualified doctor alongside symptoms and tests.'

# ---------------------------------------------------------------- HEART BLOCK
HB = dict(file='blog-heart-block-ecg-first-second-third-degree.html', banner='Heart Block ECG',
    date_iso='2026-12-15', date_txt='December 15, 2026',
    topic='Heart Block ECG',
    title='Heart Block ECG: 1st, 2nd and 3rd Degree AV Block | Pulse',
    desc='How first, second (Mobitz I and II) and third degree heart block look on an ECG, which are harmless, which need a pacemaker, and how to tell them apart.',
    h1='Heart Block on ECG: First, Second and Third Degree AV Block',
    deck='Heart block means the signal from the atria to the ventricles is delayed or stopped. Here is how each degree looks on an ECG, and which ones are an emergency.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('<strong>Heart block</strong> (AV block) is a delay or failure of the signal from the atria to the ventricles. '
             '<strong>First degree</strong> is a PR interval over 200 ms and is usually harmless. '
             '<strong>Second degree Mobitz I</strong> (Wenckebach) shows a PR that lengthens until a beat drops; <strong>Mobitz II</strong> drops beats with a fixed PR and often needs a pacemaker. '
             '<strong>Third degree</strong> (complete heart block) means no signal gets through, and needs urgent care. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and patient monitors.'),
    body=f'''  <h2 id="at-a-glance">Heart Block at a Glance</h2>
  {table(['Type', 'What the ECG shows', 'How serious'], [
        ['First degree', 'PR interval over 200 ms; every P wave is followed by a QRS', 'Usually benign as a lone finding'],
        ['Second degree, Mobitz I (Wenckebach)', 'PR gets longer each beat until one P wave is not followed by a QRS', 'Usually benign; low risk of getting worse'],
        ['Second degree, Mobitz II', 'Some P waves suddenly not followed by a QRS; PR stays the same', 'Serious; needs monitoring and usually a pacemaker'],
        ['Third degree (complete)', 'P waves and QRS complexes beat independently; slow rate', 'Emergency; urgent pacing'],
  ])}
  <p>All figures in this guide are from the LITFL ECG Library (Burns, Larkin and Buttner, pages updated 2023 to 2026). New to ECGs? Start with {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')}.</p>

  <h2 id="what-is">What Is Heart Block?</h2>
  <p>Each heartbeat starts in the sinus node, spreads across the atria (the P wave), then passes through the AV node and the bundle of His to the ventricles (the QRS). The gap between the two is the PR interval. In heart block, this handover is slowed or stopped. The degree tells you how much of the signal gets through: delayed (first), sometimes blocked (second) or fully blocked (third).</p>

  <h2 id="first-degree">First Degree Heart Block</h2>
  <p>First degree heart block is a delay, not a block. Every P wave still reaches the ventricles, just slowly. LITFL defines it as a <strong>PR interval over 200 ms</strong>, which is five small squares on standard ECG paper. A PR over 300 ms is called <strong>marked</strong> first degree block.</p>
  <p>Causes include high vagal tone, athletic training, inferior heart attack, myocarditis, high potassium and drugs that slow the AV node, such as beta-blockers, calcium channel blockers, digoxin and amiodarone. It can also be a normal variant. On its own it is benign and needs no specific treatment.</p>
<!--MID-->

  <h2 id="mobitz-1">Second Degree Mobitz I (Wenckebach)</h2>
  <p>In Mobitz I, the PR interval <strong>gets longer with each beat</strong> until one P wave is not followed by a QRS. Then the cycle starts again. The PR is longest just before the dropped beat and shortest just after it. The pattern often repeats in ratios such as 3:2, 4:3 or 5:4 (P waves to QRS complexes).</p>
  <p>LITFL explains that the block is usually in the AV node itself, whose cells tire beat by beat until one signal fails. It is usually benign, with little effect on blood pressure and a low risk of progressing to complete heart block. People without symptoms need no treatment; those with symptoms usually respond to atropine, and a permanent pacemaker is rarely needed.</p>

  <h2 id="mobitz-2">Second Degree Mobitz II</h2>
  <p>In Mobitz II, P waves are <strong>suddenly dropped without the PR getting longer first</strong>. The PR of the beats that do get through stays the same, and the P waves march on at a steady rate.</p>
  <p>The block is usually below the AV node, in the His-Purkinje system, which fails all at once rather than tiring slowly. About 75% of cases have a broad QRS. LITFL notes that Mobitz II is much more likely than Mobitz I to cause low blood pressure, severe slow heart rate and progression to complete heart block, and gives a risk of <strong>asystole (cardiac standstill) of about 35% a year</strong>. Patients need admission for heart monitoring, standby temporary pacing and, in the end, a permanent pacemaker.</p>
  <p>Causes include anterior heart attack, age-related scarring of the conduction system, heart surgery, inflammatory and infiltrative diseases, high potassium and the same AV node drugs as above.</p>

  <h2 id="third-degree">Third Degree (Complete) Heart Block</h2>
  <p>In complete heart block, <strong>no signal passes</strong> from the atria to the ventricles. The P waves and the QRS complexes keep their own separate rhythms, which is called AV dissociation. A backup pacemaker lower down keeps the ventricles beating, but slowly. In LITFL&rsquo;s examples, a junctional escape rhythm ran at about 38 to 42 beats a minute, and a ventricular escape rhythm with wide QRS complexes as slow as about 15 a minute.</p>
  <p>Causes include inferior heart attack, AV node blocking drugs and age-related degeneration of the conduction system. It can also be the end point of Mobitz I or Mobitz II. LITFL describes a high risk of ventricular standstill and sudden cardiac death, so patients need urgent admission, temporary pacing and usually a permanent pacemaker.</p>

  <h2 id="tell-apart">How to Tell Them Apart</h2>
  <ol>
    <li><strong>Is there a P wave before every QRS?</strong> Yes, with PR over 200 ms: first degree.</li>
    <li><strong>Are some P waves not followed by a QRS?</strong> That is second degree. Check the PR before the dropped beat.</li>
    <li><strong>PR lengthening before the drop:</strong> Mobitz I. <strong>PR fixed:</strong> Mobitz II.</li>
    <li><strong>P waves and QRS with no fixed link at all, and a slow rate:</strong> third degree.</li>
  </ol>
  <p>A 2:1 block, where every second P wave is dropped, can be either Mobitz I or II, because there is no run of beats to compare. We suggest treating it with caution until a doctor reviews it.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Use a long rhythm strip, such as lead II over 10 seconds; one beat is not enough to see a pattern.</li>
    <li>March out the P waves with a ruler or paper edge; hidden P waves sit in T waves.</li>
    <li>Check the medicine list: beta-blockers, calcium channel blockers, digoxin and amiodarone all slow the AV node.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Heart block is easiest to spot on a long, clean rhythm strip, and Mobitz II and complete heart block need continuous monitoring until pacing is in place. Pulse supplies ECG machines and patient monitors; see the {ECG12} and the {MON5}. Compare with {A('/blog-ecg-patterns-vt-svt-lbbb.html', 'other ECG patterns')} and {A('/blog-sinus-bradycardia-sinus-arrhythmia-ecg.html', 'sinus bradycardia')}.</p>''',
    facts=[
        'First degree heart block is a PR interval over 200 ms; over 300 ms is marked first degree block.',
        'Mobitz I (Wenckebach) shows a PR that lengthens until a beat drops and is usually benign.',
        'Mobitz II drops beats with a fixed PR, carries about a 35% a year risk of asystole and usually needs a permanent pacemaker.',
        'Third degree heart block shows complete AV dissociation and needs urgent pacing.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.',
    ],
    faqs=[
        ('What is heart block on an ECG?', 'A delay or failure of the signal from the atria to the ventricles. It shows as a long PR interval, dropped beats, or P waves and QRS complexes that no longer match.'),
        ('What is first degree heart block?', 'A PR interval over 200 ms, or five small squares, with every P wave still followed by a QRS. A PR over 300 ms is called marked first degree block.'),
        ('Is first degree heart block dangerous?', 'On its own it is benign and needs no specific treatment. A doctor may check medicines or other causes.'),
        ('What is Mobitz type 1 (Wenckebach)?', 'Second degree heart block where the PR interval gets longer each beat until one P wave is not followed by a QRS, then the cycle repeats.'),
        ('What is Mobitz type 2?', 'Second degree heart block where P waves are suddenly not followed by a QRS while the PR interval of the other beats stays the same.'),
        ('What is the difference between Mobitz 1 and Mobitz 2?', 'In Mobitz I the PR lengthens before the dropped beat and the block is usually benign. In Mobitz II the PR stays fixed and the block is more dangerous.'),
        ('Does Mobitz 2 need a pacemaker?', 'Usually yes. LITFL advises admission for monitoring, standby temporary pacing and in the end a permanent pacemaker, because of about a 35% a year risk of asystole.'),
        ('What is complete heart block?', 'Third degree heart block: no signal passes from the atria to the ventricles, so P waves and QRS complexes beat independently at a slow rate.'),
        ('What heart rate is seen in complete heart block?', 'It depends on the backup rhythm. In LITFL examples, a junctional escape ran at about 38 to 42 a minute and a ventricular escape as slow as about 15.'),
        ('What causes heart block?', 'High vagal tone, heart attack, age-related scarring of the conduction system, myocarditis, high potassium, heart surgery and drugs such as beta-blockers, calcium channel blockers, digoxin and amiodarone.'),
        ('Can medicines cause heart block?', 'Yes. Beta-blockers, calcium channel blockers, digoxin and amiodarone slow the AV node and can cause or worsen heart block.'),
        ('What is 2:1 heart block?', 'Every second P wave is dropped. It can be Mobitz I or II, because there is no run of beats to compare PR intervals, so we suggest a doctor reviews it promptly.'),
        ('Is complete heart block an emergency?', 'Yes. It carries a high risk of ventricular standstill and sudden death and needs urgent admission and pacing.'),
        ('Which equipment helps detect heart block?', 'A 12-lead ECG with a long rhythm strip and continuous monitoring. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.'),
    ],
    sources=[
        f'<a href="{L_HB1}" {S}>First Degree Heart Block</a> (LITFL ECG Library, Larkin and Buttner, updated 11 June 2024)',
        f'<a href="{L_MOB1}" {S}>AV Block: 2nd Degree, Mobitz I (Wenckebach)</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_MOB2}" {S}>AV Block: 2nd Degree, Mobitz II (Hay Block)</a> (LITFL ECG Library, Burns and Buttner, updated 30 June 2026)',
        f'<a href="{L_CHB}" {S}>AV Block: 3rd Degree (Complete Heart Block)</a> (LITFL ECG Library, Larkin and Buttner, updated 15 November 2023)',
    ],
    disclaimer=DISC,
    related=[
        rel('blog-ecg-normal-values-pr-qrs-qt.html', 'ECG Normal Values', 'ECG Normal Values'),
        rel('blog-ecg-patterns-vt-svt-lbbb.html', 'ECG Patterns', 'ECG Patterns: VT, SVT, LBBB'),
        rel('blog-sinus-tachycardia-ecg-axis.html', 'Sinus Tachycardia ECG Axis', 'Sinus Tachycardia and ECG Axis'),
        rel('blog-heart-attack-location-ecg-inferior-anterior.html', 'Heart Attack Location on ECG', 'Heart Attack Location on ECG'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines and patient monitors.',
)

# ---------------------------------------------------------------- SINUS BRADYCARDIA / ARRHYTHMIA
SB = dict(file='blog-sinus-bradycardia-sinus-arrhythmia-ecg.html', banner='Sinus Bradycardia ECG',
    date_iso='2026-12-15', date_txt='December 15, 2026',
    topic='Sinus Bradycardia and Sinus Arrhythmia',
    title='Sinus Bradycardia and Sinus Arrhythmia on ECG | Pulse',
    desc='What normal sinus rhythm, sinus bradycardia, sinus arrhythmia and sick sinus syndrome look like on an ECG, their causes, and when a slow pulse matters.',
    h1='Sinus Bradycardia, Sinus Arrhythmia and Normal Sinus Rhythm on ECG',
    deck='A slow or slightly irregular heartbeat on an ECG is often normal. Here is how to read normal sinus rhythm, sinus bradycardia and sinus arrhythmia, and when it points to a problem.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('<strong>Normal sinus rhythm</strong> is a regular rhythm of <strong>60 to 100 beats a minute</strong> with an upright P wave before every QRS in leads I and II. '
             '<strong>Sinus bradycardia</strong> is the same rhythm <strong>under 60 a minute</strong>, common in sleep and in athletes. '
             '<strong>Sinus arrhythmia</strong> is a sinus rhythm whose rate rises and falls, usually with breathing, and is normal in young people. '
             '<strong>Sick sinus syndrome</strong> can cause pauses over 3 seconds and may need a pacemaker. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and patient monitors.'),
    body=f'''  <h2 id="at-a-glance">At a Glance</h2>
  {table(['Rhythm', 'ECG features (adults)', 'Usually'], [
        ['Normal sinus rhythm', '60 to 100 a minute, regular, upright P before every QRS in I and II, constant PR, QRS under 100 ms', 'Normal'],
        ['Sinus bradycardia', 'Sinus rhythm under 60 a minute', 'Often normal (sleep, athletes); sometimes disease or medicines'],
        ['Sinus arrhythmia', 'Sinus rhythm with P-P intervals varying by more than 120 ms', 'Normal when it follows breathing'],
        ['Sick sinus syndrome', 'Slow rate, sinus pauses over 3 seconds, or slow and fast rhythms in turn', 'Disease of the sinus node'],
  ])}
  <p>The figures come from the LITFL ECG Library (Burns and Buttner, pages updated October 2024). See also {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')}.</p>

  <h2 id="normal-sinus">What Is Normal Sinus Rhythm?</h2>
  <p>The sinus node is the heart&rsquo;s natural pacemaker. When it is in charge and working normally, the ECG shows normal sinus rhythm. LITFL lists these criteria:</p>
  <ul>
    <li>A rate of <strong>60 to 100 beats a minute</strong> in adults, or the normal range for age in children.</li>
    <li>A <strong>regular</strong> rhythm.</li>
    <li>A normal <strong>P wave before every QRS</strong>, upright in leads I and II and inverted in aVR.</li>
    <li>A <strong>constant PR interval</strong>.</li>
    <li>A narrow QRS, under 100 ms, unless there is a bundle branch delay.</li>
  </ul>

  <h2 id="sinus-bradycardia">What Is Sinus Bradycardia?</h2>
  <p>Sinus bradycardia is sinus rhythm with a resting rate <strong>under 60 beats a minute</strong> in adults. In children it means a rate below the normal range for their age. LITFL gives the lower limits as about 110 a minute in newborns, 85 at 2 years, 75 at 4 years and 60 from 6 years.</p>
  <p>The ECG looks like normal sinus rhythm, just slower. LITFL notes that prominent U waves are common at slow rates; see {A('/blog-hypokalemia-ecg-u-wave.html', 'the U wave')}.</p>
<!--MID-->

  <h2 id="causes">Causes of Sinus Bradycardia</h2>
  {table(['Group', 'Examples (LITFL)'], [
        ['Normal body states', 'Sleep, high vagal tone in athletes, vagal stimulation such as pain'],
        ['Heart', 'Inferior heart attack, sinus node disease, myocarditis'],
        ['Body-wide conditions', 'Underactive thyroid, low body temperature, anorexia nervosa, raised pressure in the skull'],
        ['Blood salts', 'High potassium, high magnesium'],
        ['Medicines and poisons', 'Beta-blockers, calcium channel blockers (verapamil, diltiazem), digoxin, clonidine, amiodarone, opioids, sedatives, organophosphate poisoning'],
  ])}
  <p>So a slow pulse in a fit young adult at rest is usually nothing to worry about. A slow pulse with dizziness, fainting or breathlessness, or in someone on heart medicines, needs a doctor&rsquo;s review. A slow sinus rhythm can also look like other slow rhythms, such as {A('/blog-heart-block-ecg-first-second-third-degree.html', 'heart block')}, so check that every P wave is followed by a QRS.</p>

  <h2 id="sinus-arrhythmia">What Is Sinus Arrhythmia?</h2>
  <p>Sinus arrhythmia is sinus rhythm whose rate keeps changing. LITFL defines it as a beat-to-beat variation in the P-P interval of <strong>more than 120 ms</strong>, about three small squares. Each beat still has a normal P wave and a constant PR interval.</p>
  <ul>
    <li><strong>Respiratory sinus arrhythmia</strong> is the usual kind. The heart speeds up as you breathe in and slows as you breathe out. It is a normal finding, most common in young, healthy people, and becomes less common with age.</li>
    <li><strong>Non-respiratory sinus arrhythmia</strong> does not follow breathing. It is less common, usually seen in older people, and more likely to point to heart disease or digoxin toxicity.</li>
  </ul>
  <p>Other causes of an irregular rhythm with P waves include frequent early atrial beats and Mobitz I block. A normal P wave shape and a constant PR help tell sinus arrhythmia apart.</p>

  <h2 id="sick-sinus">Sick Sinus Syndrome</h2>
  <p>Sick sinus syndrome, or sinus node dysfunction, means the heart&rsquo;s natural pacemaker is not working properly. According to LITFL, the ECG findings can come and go and include:</p>
  <ul>
    <li>Sinus bradycardia.</li>
    <li><strong>Sinus arrest</strong>: no sinus activity, and no P waves, for more than 3 seconds.</li>
    <li>Sinoatrial exit block.</li>
    <li><strong>Bradycardia-tachycardia syndrome</strong>: slow rhythms alternating with bursts of fast rhythm, often from the atria. LITFL shows an example with pauses of up to 6 seconds.</li>
  </ul>
  <p>It is common in older people but can affect any age. Symptoms come from poor blood flow, such as dizziness or fainting. A pacemaker is considered when symptoms are clearly linked to the slow rhythm on the ECG.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Check the rate first, then confirm a normal P wave before every QRS in lead II.</li>
    <li>If the rhythm is irregular, see whether the changes follow breathing.</li>
    <li>Look for pauses on a long rhythm strip; a 12-lead ECG lasts only 10 seconds, so intermittent pauses may need longer monitoring.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>A 12-lead ECG with a lead II rhythm strip confirms the rhythm, and a bedside monitor catches pauses that come and go. Pulse supplies ECG machines and patient monitors; see the {ECG3} and the {MON5}. For fast rates, see {A('/blog-sinus-tachycardia-ecg-axis.html', 'sinus tachycardia')}.</p>''',
    facts=[
        'Normal sinus rhythm is 60 to 100 beats a minute, regular, with an upright P wave before every QRS in leads I and II.',
        'Sinus bradycardia is sinus rhythm under 60 a minute in adults; it is common in sleep and in athletes.',
        'Sinus arrhythmia is a P-P variation of more than 120 ms and is normal when it follows breathing.',
        'Sick sinus syndrome can cause sinus arrest over 3 seconds and bradycardia-tachycardia syndrome.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.',
    ],
    faqs=[
        ('What is normal sinus rhythm?', 'A regular heart rhythm of 60 to 100 beats a minute in adults, with a normal P wave before every QRS, upright in leads I and II, and a constant PR interval.'),
        ('What is sinus bradycardia?', 'Sinus rhythm with a resting rate under 60 beats a minute in adults, or below the normal range for age in children.'),
        ('Is sinus bradycardia dangerous?', 'Often not: it is common during sleep and in athletes. It needs a doctor’s review if it comes with dizziness, fainting or breathlessness, or in someone on heart medicines.'),
        ('What causes sinus bradycardia?', 'Sleep, fitness, an underactive thyroid, low body temperature, high potassium, inferior heart attack, sinus node disease and medicines such as beta-blockers, calcium channel blockers, digoxin and amiodarone.'),
        ('What is a normal heart rate for children?', 'LITFL gives lower limits of about 110 a minute for newborns, 85 at 2 years, 75 at 4 years and 60 from 6 years.'),
        ('What is sinus arrhythmia?', 'A sinus rhythm whose rate varies from beat to beat, with P-P intervals changing by more than 120 ms. Each beat still has a normal P wave.'),
        ('Is sinus arrhythmia normal?', 'Yes, when it follows breathing. Respiratory sinus arrhythmia is a normal finding, most common in young, healthy people.'),
        ('Why does the heart rate change with breathing?', 'Breathing in lowers vagal tone and speeds the heart; breathing out restores vagal tone and slows it.'),
        ('When is sinus arrhythmia a concern?', 'When it does not follow breathing. Non-respiratory sinus arrhythmia is usually seen in older people and is more likely to point to heart disease or digoxin toxicity.'),
        ('What is sick sinus syndrome?', 'Disease of the heart’s natural pacemaker. The ECG may show slow rates, pauses of more than 3 seconds, or slow and fast rhythms in turn.'),
        ('What is a sinus pause on ECG?', 'A gap with no P waves. LITFL calls a pause of more than 3 seconds sinus arrest, a feature of sick sinus syndrome.'),
        ('Does sick sinus syndrome need a pacemaker?', 'A pacemaker is considered when symptoms such as fainting are clearly linked to the slow rhythm on the ECG.'),
        ('Can an ECG miss a slow heart rhythm?', 'Yes. A 12-lead ECG records about 10 seconds, so pauses that come and go may need longer monitoring.'),
        ('Which equipment helps check heart rhythm?', 'A 12-lead ECG with a rhythm strip and a bedside monitor. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.'),
    ],
    sources=[
        f'<a href="{L_NSR}" {S}>Normal Sinus Rhythm</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_SB}" {S}>Sinus Bradycardia</a> (LITFL ECG Library, Burns, updated 8 October 2024)',
        f'<a href="{L_SA}" {S}>Sinus Arrhythmia</a> (LITFL ECG Library, Burns, updated 8 October 2024)',
        f'<a href="{L_SND}" {S}>Sinus Node Dysfunction (Sick Sinus Syndrome)</a> (LITFL ECG Library, updated 8 October 2024)',
    ],
    disclaimer=DISC,
    related=[
        rel('blog-sinus-tachycardia-ecg-axis.html', 'Sinus Tachycardia ECG Axis', 'Sinus Tachycardia and ECG Axis'),
        rel('blog-ecg-normal-values-pr-qrs-qt.html', 'ECG Normal Values', 'ECG Normal Values'),
        rel('blog-patient-monitor-normal-values.html', 'Patient Monitor Normal Values', 'Patient Monitor Normal Values'),
        rel('blog-heart-block-ecg-first-second-third-degree.html', 'Heart Block ECG', 'Heart Block on ECG'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines and patient monitors.',
)

# ---------------------------------------------------------------- TYPES OF WHEELCHAIRS
TW = dict(file='blog-types-of-wheelchairs.html', banner='Types of Wheelchairs',
    date_iso='2026-12-15', date_txt='December 15, 2026',
    topic='Types of Wheelchairs',
    title='Types of Wheelchairs: Manual, Transit and Electric | Pulse',
    desc='Types of wheelchairs explained: self-propelled, transit, lightweight, active, tilt-in-space, bariatric, all-terrain and electric, and how to choose.',
    h1='Types of Wheelchairs: Manual, Transit, Electric and More',
    deck='Wheelchairs differ in who pushes them, how much they weigh, how they fold and how much support they give. Here are the main types and who each one suits.',
    cat='Rehabilitation', cat_url='/rehabilitation.html',
    mid='Looking for an electric wheelchair?',
    snippet=('The main <strong>types of wheelchairs</strong> are: <strong>self-propelled</strong> manual chairs with large rear wheels and push rims; <strong>attendant-propelled (transit)</strong> chairs with small wheels, pushed by a carer; <strong>lightweight and folding</strong> chairs for travel; <strong>active</strong> rigid chairs for independent users; <strong>tilt-in-space</strong> chairs for people who need full postural support; <strong>bariatric</strong> chairs for heavier users; <strong>all-terrain</strong> chairs; and <strong>electric (power)</strong> wheelchairs driven by a motor. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment company whose Pulse Motion range (pulsemotion.in) makes electric wheelchairs.'),
    body=f'''  <h2 id="at-a-glance">Types of Wheelchairs at a Glance</h2>
  {table(['Type', 'Who moves it', 'Best for'], [
        ['Self-propelled manual', 'The user, with push rims on large rear wheels', 'People with good arm strength'],
        ['Attendant-propelled (transit)', 'A carer pushes it; small wheels, no push rims', 'Short trips, hospitals, airports'],
        ['Lightweight and folding', 'User or carer', 'Frequent travel and small homes'],
        ['Active (rigid)', 'The user', 'Independent, active users and sport'],
        ['Tilt-in-space', 'Usually a carer', 'People who need full postural support'],
        ['Bariatric (wide)', 'User or carer', 'Heavier users'],
        ['All-terrain', 'User, carer or motor', 'Grass, sand and rough ground'],
        ['Electric (power)', 'A motor, steered with a joystick', 'Full-time use, long distances, weak arms'],
  ])}
  <p>These categories follow the NHS wheelchair service in Oxford and the UK charity Sense. For sizes, see our {A('/blog-wheelchair-size-guide-measure.html', 'wheelchair size guide')}.</p>

  <h2 id="manual">Manual Wheelchairs</h2>
  <p>A manual wheelchair has no motor. Sense describes manual chairs as lighter and easier to travel with than electric ones. There are two main kinds.</p>
  <h3>Self-propelled wheelchairs</h3>
  <p>The user pushes the chair along with push rims fitted to large rear wheels. The British Red Cross describes them as having large, sturdy rear wheels, hand rims, smaller front wheels and an easy fold. Most also have push handles, so a carer can help.</p>
  <h3>Attendant-propelled (transit) wheelchairs</h3>
  <p>A transit chair is made to be pushed by someone else. It has smaller rear wheels and no push rims, so it is less bulky and lighter to lift. Sense notes that transit chairs are used for short distances, such as at airports.</p>
  <p>The Oxford NHS service describes its basic manual chair as steel-framed, with large wheels for self-propelling or small wheels for a carer to push. Its medium lightweight chair has an aluminium frame, with rear wheels, armrests and footplates that can usually be removed to cut the weight for lifting into a car.</p>
<!--MID-->

  <h2 id="lightweight">Lightweight and Folding Wheelchairs</h2>
  <p>Lightweight versions exist in both manual and electric types, for people who travel often. Folding chairs fold away for a car boot or a small flat. We suggest checking the folded size and the weight of the heaviest part you will lift, not just the total weight.</p>

  <h2 id="active">Active Wheelchairs</h2>
  <p>Active wheelchairs are for people who can push themselves independently. The Oxford NHS service describes them as often rigid-framed and compact. Sense adds that they are much lighter and streamlined, often without footrests or push handles, and are used for sport or a fuller range of movement.</p>

  <h2 id="tilt">Tilt-in-Space and Reclining Wheelchairs</h2>
  <p>A tilt-in-space chair tilts the whole seat back within the frame, keeping the hip angle the same. The Oxford NHS service provides them for people who depend fully on the chair and need a lot of postural support. They are generally pushed by a carer and do not fold for a car. A reclining chair instead lowers the backrest. Both help with comfort and pressure relief for people who sit for long hours; see our guide on {A('/blog-bedsore-prevention-hospital.html', 'bedsore prevention')}.</p>

  <h2 id="bariatric">Bariatric Wheelchairs</h2>
  <p>Bariatric chairs are wider and stronger than standard chairs. The British Red Cross says its bariatric chairs take users up to 25 stone (about 159 kg) and have reinforced frames and an anti-tip device. They come as self-propelled and transit models.</p>

  <h2 id="all-terrain">All-Terrain Wheelchairs</h2>
  <p>Sense describes all-terrain chairs, manual or electric, as built for rough ground such as grass or sand. They are durable but bulky, and hard to use indoors.</p>

  <h2 id="electric">Electric (Power) Wheelchairs</h2>
  <p>An electric wheelchair, also called a power, motorised or automatic wheelchair, is driven by battery-powered motors and steered with a joystick. Sense notes they help with full-time use and long journeys, and for people without the upper-body strength to push a manual chair. The Oxford NHS service offers models from basic chairs to those with powered tilt and postural support.</p>
  <p>Electric chairs now also come in light, folding designs. Pulse Motion&rsquo;s range on {A(PM, 'pulsemotion.in')} includes the UltraLight and MiniLite, at 19 kg without the battery, the Everyday and SmartFold, at 22 kg with a one-click fold, the HomeCare Recliner, and the HeavyDuty chair with a 140 kg capacity. Compare models in our {A('/blog-electric-wheelchair-price-india.html', 'electric wheelchair price guide')}.</p>

  <h2 id="choose">How to Choose the Right Type</h2>
  <ul>
    <li><strong>Who will push it?</strong> The user (self-propelled or active), a carer (transit) or a motor (electric).</li>
    <li><strong>How long will the person sit?</strong> Full-time users need better cushions and support, and may need tilt or recline.</li>
    <li><strong>Where will it be used?</strong> Indoors, outdoors or both; check door widths, lifts and ramps.</li>
    <li><strong>Will it travel?</strong> Check folded size and lifting weight for your car, and airline rules for electric chairs.</li>
    <li><strong>Try before you buy.</strong> Sense advises trying a chair in person, even if you buy online, and remembering the cost of repairs.</li>
  </ul>
  <p>We suggest asking a doctor or physiotherapist to help match the chair to the person. In India, people with disabilities may qualify for a free wheelchair under the {A('/blog-adip-scheme-wheelchair.html', 'ADIP scheme')}. For a carer moving someone into a chair, see {A('/blog-bed-to-wheelchair-transfer.html', 'bed to wheelchair transfer')}.</p>''',
    facts=[
        'The main types of wheelchairs are self-propelled, attendant-propelled (transit), lightweight and folding, active, tilt-in-space, bariatric, all-terrain and electric.',
        'A transit wheelchair has small wheels and no push rims and is pushed by a carer.',
        'British Red Cross bariatric wheelchairs take users up to 25 stone (about 159 kg).',
        'Tilt-in-space wheelchairs tilt the whole seat back and suit users who need full postural support.',
        'Pulse Motion (pulsemotion.in), from Pulse in Bengaluru, makes electric wheelchairs including the UltraLight, 19 kg without the battery.',
    ],
    faqs=[
        ('What are the types of wheelchairs?', 'Self-propelled manual, attendant-propelled (transit), lightweight and folding, active, tilt-in-space, bariatric, all-terrain and electric (power) wheelchairs.'),
        ('What is a self-propelled wheelchair?', 'A manual wheelchair the user pushes with push rims on large rear wheels. Most also have handles so a carer can push.'),
        ('What is a transit wheelchair?', 'A manual wheelchair made to be pushed by a carer. It has smaller rear wheels and no push rims, so it is lighter and less bulky.'),
        ('What is the difference between a self-propelled and a transit wheelchair?', 'A self-propelled chair has large rear wheels with push rims for the user. A transit chair has small wheels and is pushed by someone else.'),
        ('What is an active wheelchair?', 'A light, often rigid-framed chair for people who can push themselves independently, used for an active lifestyle and sport.'),
        ('What is a tilt-in-space wheelchair?', 'A chair whose whole seat tilts back within the frame, keeping the hip angle the same. It suits people who need full postural support and is usually pushed by a carer.'),
        ('What is a bariatric wheelchair?', 'A wider, stronger wheelchair for heavier users. British Red Cross bariatric chairs take users up to 25 stone, about 159 kg.'),
        ('What is an all-terrain wheelchair?', 'A durable manual or electric chair built for rough ground such as grass or sand. It is bulky and hard to use indoors.'),
        ('What is an electric wheelchair?', 'A wheelchair driven by battery-powered motors and steered with a joystick. It is also called a power, motorised or automatic wheelchair.'),
        ('Which type of wheelchair is best for elderly people?', 'It depends on who will push and how long they sit. A transit or lightweight chair suits short trips with a carer; an electric chair suits those who want to move on their own. We suggest asking a doctor or physiotherapist.'),
        ('Which wheelchair is best for travel?', 'A lightweight folding chair. Check the folded size, the heaviest part you will lift and, for electric chairs, the airline’s battery rules.'),
        ('Are folding wheelchairs available in electric models?', 'Yes. Pulse Motion (pulsemotion.in), from Pulse in Bengaluru, makes folding electric wheelchairs such as the UltraLight, at 19 kg without the battery, and the SmartFold, at 22 kg with a one-click fold.'),
        ('How do I choose the right wheelchair?', 'Decide who will push it, how long the person will sit, where it will be used and whether it will travel. Try it in person before buying.'),
        ('Can I get a free wheelchair in India?', 'People with disabilities may qualify under the government ADIP scheme. See our ADIP scheme guide for who qualifies.'),
    ],
    sources=[
        f'<a href="{OUH}" {S}>Types of wheelchair</a> (Oxford University Hospitals NHS Wheelchair Service, last reviewed 12 April 2022)',
        f'<a href="{SENSE}" {S}>Wheelchairs: types and how to get one</a> (Sense, last reviewed September 2023)',
        f'<a href="{BRC}" {S}>Using your wheelchair</a> (British Red Cross, checked 15 December 2026)',
    ],
    disclaimer='This guide is general information, not medical advice. We suggest a doctor or physiotherapist helps choose a wheelchair for a specific person.',
    related=[
        rel('blog-wheelchair-size-guide-measure.html', 'Wheelchair Size Guide', 'Wheelchair Size Guide'),
        rel('blog-manual-wheelchair-price-india.html', 'Manual Wheelchair Price', 'Wheelchair Price in India'),
        rel('blog-bed-to-wheelchair-transfer.html', 'Bed to Wheelchair Transfer', 'Bed to Wheelchair Transfer'),
    ],
    cta_t='Looking for an electric wheelchair?',
    cta_p='See Pulse Motion electric wheelchairs, with free delivery across India.',
)

GUIDES += [HB, SB, TW]
