L_PERI = 'https://litfl.com/pericarditis-ecg-library/'
L_C032 = 'https://litfl.com/ecg-case-032/'
AAFP = 'https://www.aafp.org/pubs/afp/issues/1998/0215/p699.html'
L_DIGE = 'https://litfl.com/digoxin-effect-ecg-library/'
L_DIGT = 'https://litfl.com/digoxin-toxicity-ecg-library/'
L_DIGC = 'https://litfl.com/digoxin-toxicity/'
L_PACE = 'https://litfl.com/pacemaker-rhythms-normal-patterns/'
L_PMAL = 'https://litfl.com/pacemaker-malfunction-ecg-library/'
NHS_PM = 'https://www.nhs.uk/tests-and-treatments/pacemaker-implantation/'
BHF_PM = 'https://www.bhf.org.uk/informationsupport/treatments/pacemakers'

ECG12 = A('/critical-care/12-channel-ecg-machine/', 'Pulse 12-channel ECG machine')
ECG6 = A('/critical-care/6-channel-ecg-machine/', '6-channel ECG machine')
ECG3 = A('/critical-care/3-channel-ecg-machine/', '3-channel ECG machine')
MON5 = A('/critical-care/5-para-patient-monitor/', '5-para patient monitor')
MON7 = A('/critical-care/7-para-patient-monitor/', '7-para patient monitor')
DISC = 'This guide is general information for learning, not medical advice. ECGs must be interpreted by a qualified doctor alongside symptoms and tests.'

# ---------------------------------------------------------------- PERICARDITIS
PC = dict(file='blog-pericarditis-ecg-stages.html', banner='Pericarditis ECG',
    date_iso='2026-12-17', date_txt='December 17, 2026',
    topic='Pericarditis on ECG',
    title='Pericarditis ECG: Stages, PR Depression vs STEMI | Pulse',
    desc='How pericarditis looks on an ECG: widespread ST elevation, PR depression, the four stages, and how to tell it from a heart attack or early repolarisation.',
    h1='Pericarditis on ECG: Stages, PR Depression and STEMI Differences',
    deck='Pericarditis can make an ECG look like a heart attack. Here are its classic signs, how they change over the weeks, and the clues that tell it apart from STEMI.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('<strong>Acute pericarditis</strong> (inflammation of the sac around the heart) shows on an ECG as <strong>widespread, concave ST elevation with PR depression</strong> in most leads, and the opposite (<strong>ST depression and PR elevation) in aVR</strong>. '
             'The ST elevation is usually modest, about 0.5 to 1 mm, and the changes evolve through four stages over several weeks. '
             'Unlike a heart attack, there is no reciprocal ST depression outside aVR and V1. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and patient monitors.'),
    body=f'''  <h2 id="at-a-glance">Pericarditis ECG at a Glance</h2>
  {table(['Feature', 'What the ECG shows'], [
        ['ST segment', 'Widespread concave (saddle-shaped) elevation, usually 0.5 to 1 mm, in I, II, III, aVL, aVF and V2 to V6'],
        ['PR segment', 'Depressed in most leads'],
        ['Lead aVR (and sometimes V1)', 'Reciprocal ST depression and PR elevation'],
        ['Heart rate', 'Sinus tachycardia is common'],
        ['Spodick sign', 'Downsloping TP segment, best seen in lead II'],
  ])}
  <p>The features in this guide come from the LITFL ECG Library (Burns and Buttner, updated October 2024) and American Family Physician. For normal ST values, see {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')}.</p>

  <h2 id="what-is">What Is Pericarditis?</h2>
  <p>The pericardium is the thin sac around the heart. Pericarditis means this sac is inflamed. It can follow an infection, an injury or another illness. It often causes sharp chest pain, breathlessness and ECG changes that shift over the weeks. LITFL notes that an early heart scan (echo) helps check for fluid around the heart.</p>

  <h2 id="ecg-features">Classic ECG Features</h2>
  <ul>
    <li><strong>Widespread concave ST elevation</strong> in most limb leads (I, II, III, aVL, aVF) and chest leads (V2 to V6), not limited to one artery&rsquo;s territory.</li>
    <li><strong>PR depression</strong> in the same leads. It reflects inflammation of the atria.</li>
    <li><strong>Reciprocal ST depression and PR elevation in aVR</strong>, and sometimes V1.</li>
    <li><strong>Sinus tachycardia</strong> is common.</li>
    <li><strong>Spodick sign:</strong> a downsloping TP segment, best seen in lead II.</li>
  </ul>
<!--MID-->

  <h2 id="stages">The Four Stages of Pericarditis on ECG</h2>
  {table(['Stage', 'Timing (approximate)', 'ECG'], [
        ['1', 'First two weeks', 'Widespread ST elevation and PR depression, with reciprocal changes in aVR'],
        ['2', 'About 1 to 3 weeks', 'ST segments return to normal; T waves flatten'],
        ['3', 'From about 3 weeks', 'T wave inversion'],
        ['4', 'Several weeks onward', 'ECG returns to normal'],
  ])}
  <p>LITFL notes that fewer than half of patients go through all four stages, so a single ECG may show only some of these changes. For T wave changes, see {A('/blog-t-wave-ecg-inverted-tall-abnormal.html', 'T wave on ECG')}.</p>

  <h2 id="vs-stemi">Pericarditis vs Heart Attack (STEMI)</h2>
  {table(['Clue', 'Pericarditis', 'STEMI'], [
        ['Where the ST elevation is', 'Widespread, many territories', 'Usually one artery&rsquo;s territory'],
        ['Shape of ST elevation', 'Concave', 'Often convex or horizontal'],
        ['Reciprocal ST depression', 'Only in aVR and V1', 'In leads facing away from the infarct'],
        ['ST elevation III vs II', 'Not greater in III', 'Greater in III than II suggests inferior STEMI'],
        ['PR depression', 'Common', 'Seen in about 12% of STEMI'],
  ])}
  <p>Because no single clue is perfect, LITFL advises serial ECGs for any patient with chest pain. See {A('/blog-heart-attack-location-ecg-inferior-anterior.html', 'heart attack location on ECG')} and {A('/blog-st-depression-ecg-nstemi.html', 'ST depression on ECG')}.</p>

  <h2 id="vs-ber">Pericarditis vs Benign Early Repolarisation</h2>
  <p>Benign early repolarisation (BER) is a harmless pattern, common in young people. It also shows concave ST elevation. LITFL lists these differences, but notes they are not fully reliable:</p>
  <ul>
    <li><strong>ST/T ratio in V6:</strong> divide the ST elevation by the T wave height. <strong>Above 0.25 favours pericarditis</strong>; below 0.25 favours BER.</li>
    <li><strong>PR depression</strong> favours pericarditis.</li>
    <li>BER usually has ST elevation mainly in the chest leads, prominent T waves and a &ldquo;fish-hook&rdquo; J point, often in V4, and changes that stay stable over time.</li>
  </ul>

  <h2 id="causes">Causes of Pericarditis</h2>
  <ul>
    <li>Viral infection (for example coxsackie virus) is the most common; bacterial, fungal and tuberculous infection also occur.</li>
    <li>Autoimmune diseases such as lupus (SLE) and rheumatic fever.</li>
    <li>Kidney failure (uraemia); see {A('/blog-when-is-dialysis-needed.html', 'when dialysis is needed')}.</li>
    <li>After a heart attack or heart surgery (Dressler&rsquo;s syndrome), and after chest injury.</li>
    <li>Cancer-related syndromes, some drugs (such as isoniazid and cyclosporin) and radiotherapy.</li>
  </ul>
  <p><strong>Myopericarditis</strong> means the heart muscle is also involved, shown by raised cardiac enzymes.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Look at every lead: pericarditis ST elevation is widespread, not regional.</li>
    <li>Check aVR for PR elevation and ST depression.</li>
    <li>Look for reciprocal ST depression elsewhere; if present, think STEMI first.</li>
    <li>Repeat the ECG and compare; we suggest a doctor always confirms the reading.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Telling pericarditis from a heart attack depends on a clean 12-lead ECG and repeat tracings. Pulse supplies ECG machines and patient monitors; see the {ECG12} and the {MON7}.</p>''',
    facts=[
        'Acute pericarditis shows widespread concave ST elevation with PR depression, and ST depression with PR elevation in aVR.',
        'ST elevation in pericarditis is usually about 0.5 to 1 mm.',
        'Pericarditis ECG changes evolve through four stages over several weeks; fewer than half of patients show all four.',
        'An ST/T ratio above 0.25 in V6 favours pericarditis over benign early repolarisation.',
        'Reciprocal ST depression outside aVR and V1 points to STEMI rather than pericarditis.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.',
    ],
    faqs=[
        ('What does pericarditis look like on an ECG?', 'Widespread concave ST elevation with PR depression in most leads, plus ST depression and PR elevation in aVR. Sinus tachycardia is common.'),
        ('What are the four stages of pericarditis on ECG?', 'Stage 1: ST elevation and PR depression. Stage 2: ST normalises and T waves flatten. Stage 3: T waves invert. Stage 4: the ECG returns to normal.'),
        ('How long do pericarditis ECG changes last?', 'Stage 1 occurs in the first two weeks, T wave inversion from about three weeks, and the ECG returns to normal over several weeks.'),
        ('Does every patient go through all four stages?', 'No. LITFL notes fewer than half of patients show all four stages.'),
        ('What is PR depression?', 'A PR segment that sits below the baseline. It is a common sign of pericarditis, though it can appear in about 12% of STEMI.'),
        ('What happens in lead aVR in pericarditis?', 'aVR shows the opposite of other leads: ST depression and PR elevation.'),
        ('How do you tell pericarditis from a heart attack on ECG?', 'Pericarditis ST elevation is widespread and concave, with no reciprocal ST depression outside aVR and V1. STEMI is usually regional, often convex, with reciprocal changes.'),
        ('What is the ST/T ratio in pericarditis?', 'ST elevation divided by T wave height in V6. Above 0.25 favours pericarditis; below 0.25 favours benign early repolarisation.'),
        ('What is Spodick sign?', 'A downsloping TP segment, best seen in lead II, seen in acute pericarditis.'),
        ('What is the most common cause of pericarditis?', 'Viral infection, such as coxsackie virus. Other causes include TB, autoimmune disease, kidney failure, heart attack or heart surgery, injury, some drugs and radiotherapy.'),
        ('What is Dressler syndrome?', 'Pericarditis that develops after a heart attack or heart surgery.'),
        ('What is myopericarditis?', 'Pericarditis with heart muscle involvement, shown by raised cardiac enzymes.'),
        ('Can pericarditis cause a fast heart rate?', 'Yes. Sinus tachycardia is common in acute pericarditis.'),
        ('Which equipment helps diagnose pericarditis?', 'A 12-lead ECG with repeat tracings, plus echocardiography. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.'),
    ],
    sources=[
        f'<a href="{L_PERI}" {S}>Pericarditis</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_C032}" {S}>ECG Case 032: pericarditis vs early repolarisation</a> (LITFL Top 100 ECG, checked 17 December 2026)',
        f'<a href="{AAFP}" {S}>Electrocardiographic Manifestations and Differential Diagnosis of Acute Pericarditis</a> (American Family Physician, 15 February 1998)',
    ],
    disclaimer=DISC,
    related=[
        rel('blog-st-depression-ecg-nstemi.html', 'ST Depression ECG', 'ST Depression on ECG'),
        rel('blog-heart-attack-location-ecg-inferior-anterior.html', 'Heart Attack Location on ECG', 'Heart Attack Location on ECG'),
        rel('blog-t-wave-ecg-inverted-tall-abnormal.html', 'T Wave ECG', 'T Wave on ECG'),
        rel('blog-ecg-normal-values-pr-qrs-qt.html', 'ECG Normal Values', 'ECG Normal Values'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines and patient monitors.',
)

# ---------------------------------------------------------------- DIGOXIN
DG = dict(file='blog-digoxin-effect-toxicity-ecg.html', banner='Digoxin ECG',
    date_iso='2026-12-17', date_txt='December 17, 2026',
    topic='Digoxin Effect and Toxicity on ECG',
    title='Digoxin ECG: Effect vs Toxicity, Reverse Tick | Pulse',
    desc='How digoxin changes the ECG: reverse tick ST depression of digoxin effect, and toxicity rhythms such as bigeminy, AV block and bidirectional VT.',
    h1='Digoxin on ECG: Digoxin Effect vs Digoxin Toxicity',
    deck='Digoxin leaves a typical mark on the ECG even at normal doses. Toxicity looks different. Here is how to tell the two apart, and which rhythms are a warning sign.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing a patient monitor?',
    snippet=('<strong>Digoxin effect</strong> is the normal ECG change in people taking digoxin: <strong>downsloping &ldquo;reverse tick&rdquo; ST depression</strong>, flat or inverted T waves and a <strong>short QT</strong>. It does not mean toxicity. '
             '<strong>Digoxin toxicity</strong> shows as arrhythmias, most often <strong>frequent PVCs</strong> (including bigeminy), plus slow AF, AV block, atrial tachycardia with block and <strong>bidirectional VT</strong>. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and patient monitors.'),
    body=f'''  <h2 id="at-a-glance">Digoxin Effect vs Toxicity at a Glance</h2>
  {table(['', 'Digoxin effect', 'Digoxin toxicity'], [
        ['What it means', 'The patient is taking digoxin', 'Too much digoxin effect on the heart'],
        ['ECG', '&ldquo;Reverse tick&rdquo; ST depression, flat or inverted T waves, short QT, mild PR prolongation', 'Arrhythmias: frequent PVCs, bigeminy, slow AF, AV block, atrial tachycardia with block, bidirectional VT'],
        ['Symptoms', 'None from the ECG change itself', 'Nausea, vomiting, visual changes, palpitations, confusion'],
  ])}
  <p>The features in this guide come from the LITFL ECG Library and Critical Care Compendium (Burns, Buttner and Nickson). For other ST changes, see {A('/blog-st-depression-ecg-nstemi.html', 'ST depression on ECG')}.</p>

  <h2 id="what-is">What Is Digoxin?</h2>
  <p>Digoxin is an old heart medicine used to slow the heart rate in atrial fibrillation and to help some patients with heart failure. It slows conduction through the AV node and makes heart cells more excitable. LITFL notes that it has a <strong>narrow therapeutic index</strong>, meaning the gap between a helpful and a harmful level is small, and that chronic toxicity is more likely in older people and those with kidney impairment.</p>

  <h2 id="digoxin-effect">Digoxin Effect on ECG</h2>
  <p>LITFL lists these features of digoxin effect, seen at normal doses:</p>
  <ul>
    <li><strong>Downsloping ST depression</strong> with a typical &ldquo;reverse tick&rdquo; or &ldquo;Salvador Dali sagging&rdquo; shape, most obvious in the lateral leads (V4 to V6, I and aVL).</li>
    <li><strong>Flattened, inverted or biphasic T waves.</strong></li>
    <li><strong>Short QT interval.</strong></li>
    <li>Mild PR prolongation, up to 240 ms, from increased vagal effect at the AV node.</li>
    <li>Prominent U waves and peaking of the end of the T wave.</li>
  </ul>
  <p>LITFL stresses that digoxin effect on the ECG <strong>is not a marker of toxicity</strong>; it only shows the patient is taking digoxin.</p>
<!--MID-->

  <h2 id="toxicity">Digoxin Toxicity on ECG</h2>
  <p>Toxicity causes two things at once: <strong>more excitable heart cells</strong> (extra beats and fast rhythms) and <strong>slower AV conduction</strong> (heart block). The classic toxic rhythm combines both: a fast rhythm in the atria with a slow ventricular response. LITFL lists:</p>
  {table(['Rhythm', 'Notes'], [
        ['Frequent PVCs', 'The most common abnormality, including ventricular bigeminy and trigeminy'],
        ['Sinus bradycardia', 'Slow sinus rate'],
        ['Slow atrial fibrillation', 'AF with a slow ventricular rate'],
        ['Regularised AF', 'AF with complete heart block and a regular junctional escape rhythm'],
        ['AV block', 'First to third degree'],
        ['Atrial tachycardia with block', 'For example P waves at about 150 a minute with 4:1 block'],
        ['Ventricular tachycardia', 'Including polymorphic and bidirectional VT'],
  ])}
  <p><strong>Bidirectional VT</strong> is a broad-complex tachycardia whose axis flips by 180 degrees with each beat. It is strongly linked to digoxin toxicity. See {A('/blog-pvc-vpc-ecg-ectopic-beats.html', 'PVCs and bigeminy')}, {A('/blog-heart-block-ecg-first-second-third-degree.html', 'heart block')} and {A('/blog-atrial-flutter-wpw-brugada-ecg.html', 'AF and flutter')}.</p>

  <h2 id="symptoms">Symptoms of Digoxin Toxicity</h2>
  <ul>
    <li><strong>Gut:</strong> nausea, vomiting, loss of appetite, diarrhoea.</li>
    <li><strong>Vision:</strong> blurred vision, yellow or green tint, haloes around lights.</li>
    <li><strong>Heart:</strong> palpitations, fainting, breathlessness.</li>
    <li><strong>Brain:</strong> confusion, dizziness, delirium, tiredness.</li>
  </ul>

  <h2 id="risk-treatment">Risk and Treatment</h2>
  <p>According to LITFL&rsquo;s Critical Care Compendium, chronic toxicity usually develops during another illness, especially when kidney function worsens, since digoxin is cleared mainly by the kidneys. Acute poisoning can raise blood potassium. Toxicity is treated in hospital; the specific antidote is <strong>digoxin-specific antibody fragments</strong> (digoxin Fab), used for life-threatening rhythms, cardiac arrest or high potassium. LITFL reports one-week mortality of 15 to 30% in chronic toxicity, so we suggest urgent medical review for any patient on digoxin with new symptoms or a new arrhythmia. For dialysis patients, see {A('/blog-hypokalemia-ecg-u-wave.html', 'potassium and the ECG')}.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Sagging ST depression alone in a patient on digoxin is expected, not toxicity.</li>
    <li>New frequent PVCs, slow AF, heart block or a fast rhythm with block in a patient on digoxin should raise concern.</li>
    <li>Check potassium, kidney function and the digoxin level.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Suspected digoxin toxicity needs continuous heart monitoring until the rhythm settles. Pulse supplies ECG machines and patient monitors; see the {MON5} and the {ECG12}.</p>''',
    facts=[
        'Digoxin effect shows downsloping reverse tick ST depression, flat or inverted T waves and a short QT; it is not a marker of toxicity.',
        'Frequent PVCs, including bigeminy, are the most common ECG abnormality in digoxin toxicity.',
        'Digoxin toxicity can cause slow AF, AV block, atrial tachycardia with block and bidirectional VT.',
        'Chronic digoxin toxicity is more likely in older people and those with kidney impairment.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.',
    ],
    faqs=[
        ('What is digoxin effect on ECG?', 'The normal ECG change in people taking digoxin: downsloping reverse tick ST depression, flat or inverted T waves, a short QT and mild PR prolongation.'),
        ('Does digoxin effect mean toxicity?', 'No. Digoxin effect only shows the patient is taking digoxin. Toxicity shows as arrhythmias and symptoms.'),
        ('What is the reverse tick sign?', 'A downsloping, sagging ST depression caused by digoxin, also called the Salvador Dali sagging appearance.'),
        ('Which leads show digoxin effect?', 'It is most obvious in the lateral leads: V4 to V6, I and aVL.'),
        ('What is the most common ECG sign of digoxin toxicity?', 'Frequent PVCs, including ventricular bigeminy and trigeminy.'),
        ('What arrhythmias does digoxin toxicity cause?', 'Frequent PVCs, sinus bradycardia, slow AF, regularised AF, AV block, atrial tachycardia with block and VT, including bidirectional VT.'),
        ('What is bidirectional VT?', 'A broad-complex tachycardia whose axis flips by 180 degrees with each beat, strongly linked to digoxin toxicity.'),
        ('What is regularised AF?', 'AF with complete heart block and a regular junctional escape rhythm, a sign of digoxin toxicity.'),
        ('What does digoxin do to the QT interval?', 'It shortens the QT interval.'),
        ('What are the symptoms of digoxin toxicity?', 'Nausea, vomiting, loss of appetite, blurred or yellow-green vision, palpitations, fainting, confusion and tiredness.'),
        ('Who is at risk of digoxin toxicity?', 'Older people and those with kidney impairment, especially during another illness.'),
        ('How is digoxin toxicity treated?', 'In hospital, with heart monitoring. The specific antidote is digoxin-specific antibody fragments (digoxin Fab) for life-threatening cases.'),
        ('Can digoxin cause heart block?', 'Yes. Digoxin slows AV conduction, and toxicity can cause first to third degree AV block.'),
        ('Which equipment helps monitor digoxin toxicity?', 'A 12-lead ECG and a continuous patient monitor. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.'),
    ],
    sources=[
        f'<a href="{L_DIGE}" {S}>Digoxin Effect</a> (LITFL ECG Library, Burns, updated 8 October 2024)',
        f'<a href="{L_DIGT}" {S}>Digoxin Toxicity</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_DIGC}" {S}>Digoxin Toxicity</a> (LITFL Critical Care Compendium, Nickson, reviewed 11 July 2014)',
    ],
    disclaimer=DISC,
    related=[
        rel('blog-pvc-vpc-ecg-ectopic-beats.html', 'PVC ECG', 'PVC (VPC) on ECG'),
        rel('blog-heart-block-ecg-first-second-third-degree.html', 'Heart Block ECG', 'Heart Block on ECG'),
        rel('blog-st-depression-ecg-nstemi.html', 'ST Depression ECG', 'ST Depression on ECG'),
        rel('blog-atrial-flutter-wpw-brugada-ecg.html', 'Atrial Flutter WPW Brugada ECG', 'AF, Flutter, WPW and Brugada'),
    ],
    cta_t='Choosing a patient monitor?',
    cta_p='Get a quote for Pulse patient monitors and 3, 6 and 12-channel ECG machines.',
)

# ---------------------------------------------------------------- PACEMAKER
PM = dict(file='blog-pacemaker-ecg-paced-rhythm.html', banner='Pacemaker ECG',
    date_iso='2026-12-17', date_txt='December 17, 2026',
    topic='Pacemaker ECG',
    title='Pacemaker ECG: Paced Rhythm, Spikes and Modes | Pulse',
    desc='How a pacemaker shows on an ECG: pacing spikes, atrial and ventricular paced rhythms, AAI, VVI and DDD modes, magnet mode and signs of malfunction.',
    h1='Pacemaker ECG: Paced Rhythm, Pacing Spikes and Common Modes',
    deck='A pacemaker leaves small spikes on the ECG before the beats it starts. Here is how normal paced rhythms look, what the mode letters mean, and the signs that something is wrong.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('On an ECG, a pacemaker shows as <strong>narrow vertical pacing spikes</strong>. A spike before the P wave means <strong>atrial pacing</strong>; a spike before a <strong>broad QRS</strong> means <strong>ventricular pacing</strong>, which from the right ventricle looks like left bundle branch block. '
             'Common modes are <strong>AAI, VVI and DDD</strong> (DDD is the most common). No paced beats does not always mean failure: the heart may be beating well on its own. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and patient monitors.'),
    body=f'''  <h2 id="at-a-glance">Paced ECG at a Glance</h2>
  {table(['What you see', 'What it means'], [
        ['Spike, then P wave', 'Atrial pacing'],
        ['Spike, then broad QRS', 'Ventricular pacing'],
        ['Spikes before both P and QRS', 'Dual chamber (AV sequential) pacing'],
        ['No spikes, normal beats', 'Often the heart is beating on its own; not always failure'],
        ['Spike with no QRS after it', 'Failure to capture'],
        ['Spikes inside QRS complexes', 'Possible undersensing'],
  ])}
  <p>The ECG features in this guide come from the LITFL ECG Library (Burns and Buttner, updated October 2024); background on pacemakers comes from the NHS and the British Heart Foundation. See {A('/blog-heart-block-ecg-first-second-third-degree.html', 'heart block on ECG')} for common reasons people need a pacemaker.</p>

  <h2 id="what-is">What Is a Pacemaker?</h2>
  <p>A pacemaker is a small battery-powered device placed under the skin of the chest, with leads to the heart. It sends electrical pulses to keep the heart from beating too slowly. The British Heart Foundation describes three main types by the number of leads: <strong>single chamber</strong> (one lead), <strong>dual chamber</strong> (two leads) and <strong>biventricular</strong> (three leads). The NHS says the battery usually lasts 6 to 7 years and the device is checked more often as replacement approaches.</p>

  <h2 id="spikes">Pacing Spikes</h2>
  <p>LITFL describes pacing spikes as short vertical lines, usually about 2 ms wide. Their size depends on the lead: <strong>bipolar leads give smaller spikes</strong> than unipolar leads, and some are hard to see. If an ECG machine has a pacemaker detection setting, we suggest turning it on for paced patients so spikes are marked.</p>
<!--MID-->

  <h2 id="paced-rhythms">Atrial, Ventricular and Dual Chamber Pacing</h2>
  <ul>
    <li><strong>Atrial pacing:</strong> the spike comes just before the P wave. The P wave shape depends on where the lead sits.</li>
    <li><strong>Ventricular pacing:</strong> the spike comes before a <strong>broad QRS</strong>. A lead in the right ventricle gives a <strong>left bundle branch block-like</strong> QRS; a left-sided lead gives a right bundle branch block-like QRS. The ST segment and T wave normally point the <strong>opposite way</strong> to the QRS.</li>
    <li><strong>Dual chamber pacing:</strong> spikes can appear before the P wave, the QRS or both, depending on which chambers need help at the time.</li>
  </ul>
  <p>Because ventricular pacing looks like LBBB, it changes how ST segments are read; see {A('/blog-ecg-patterns-vt-svt-lbbb.html', 'LBBB on ECG')}.</p>

  <h2 id="modes">Pacemaker Codes: AAI, VVI and DDD</h2>
  <p>Pacemaker modes use a letter code (the NBG code). The first letter is the chamber paced, the second the chamber sensed, the third how it responds to sensing (I = inhibit pacing when the heart beats on its own; T = trigger pacing), the fourth rate modulation, and the fifth multisite pacing.</p>
  {table(['Mode', 'How it works', 'Typical use (LITFL)'], [
        ['AAI', 'Paces and senses the atrium; holds off if the atrium beats on its own', 'Sinus node disease with normal AV conduction'],
        ['VVI', 'Paces and senses the ventricle; holds off if the ventricle beats on its own', 'Long-term atrial fibrillation or flutter'],
        ['DDD', 'Paces and senses both atrium and ventricle', 'The most common mode'],
  ])}
  <p>A &ldquo;R&rdquo; at the end (for example DDDR) means rate modulation: the pacemaker speeds up with activity.</p>

  <h2 id="magnet">Magnet Mode</h2>
  <p>LITFL explains that placing a magnet over a pacemaker usually switches it to a fixed-rate (asynchronous) mode such as VOO or DOO, so it paces at a constant rate whatever the heart is doing; the exact response varies by maker. A magnet over an <strong>ICD</strong> (defibrillator) does something different: it switches off shock therapy.</p>

  <h2 id="malfunction">Signs of Pacemaker Malfunction</h2>
  {table(['Problem', 'What the ECG may show'], [
        ['Output failure', 'Pacing missing when it should occur'],
        ['Failure to capture', 'Pacing spikes not followed by a P wave or QRS'],
        ['Undersensing', 'Spikes falling inside or just after the patient&rsquo;s own beats'],
        ['Oversensing', 'Pacing held back by signals such as muscle activity; may not show clearly'],
        ['Pacemaker-mediated tachycardia', 'Fast paced rhythm capped at the device&rsquo;s upper rate'],
  ])}
  <p>LITFL lists causes such as a displaced or broken lead, salt imbalances and a heart attack. We suggest urgent review for any paced patient with fainting, dizziness or a slow pulse.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Look for spikes in every lead; small bipolar spikes may show in only a few.</li>
    <li>Check that each spike is followed by a P wave or QRS.</li>
    <li>Remember a paced QRS is normally broad, with ST and T pointing the opposite way.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Paced patients need clear 12-lead ECGs and, after implantation, continuous monitoring. Pulse supplies ECG machines and patient monitors; see the {ECG12}, the {ECG6} and the {MON7}.</p>''',
    facts=[
        'Pacing spikes are short vertical lines, usually about 2 ms; bipolar leads give smaller spikes.',
        'Ventricular pacing from the right ventricle gives a broad, LBBB-like QRS with discordant ST and T waves.',
        'DDD is the most common pacemaker mode; AAI suits sinus node disease with normal AV conduction, VVI long-term AF.',
        'A magnet usually switches a pacemaker to fixed-rate pacing, but switches off shocks in an ICD.',
        'Pacing spikes not followed by a P wave or QRS suggest failure to capture.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.',
    ],
    faqs=[
        ('What does a pacemaker look like on an ECG?', 'Narrow vertical pacing spikes before the P wave (atrial pacing), before a broad QRS (ventricular pacing), or both.'),
        ('What is a pacing spike?', 'A short vertical line, usually about 2 ms wide, marking the pacemaker’s electrical pulse.'),
        ('Why is a paced QRS wide?', 'The pulse starts in the ventricle muscle instead of the normal conduction system, so the signal spreads slowly. From the right ventricle it looks like LBBB.'),
        ('What does AAI mean?', 'The atrium is paced and sensed, and pacing is inhibited when the atrium beats on its own. It suits sinus node disease with normal AV conduction.'),
        ('What does VVI mean?', 'The ventricle is paced and sensed, and pacing is inhibited when the ventricle beats on its own. It is used in long-term atrial fibrillation or flutter.'),
        ('What does DDD mean?', 'Both atrium and ventricle are paced and sensed. It is the most common pacing mode.'),
        ('What does the R in DDDR mean?', 'Rate modulation: the pacemaker increases its rate with physical activity.'),
        ('Why are there no pacing spikes on my ECG?', 'Often because the heart is beating well on its own and the pacemaker is holding back. It does not always mean failure.'),
        ('What is failure to capture?', 'A pacing spike that is not followed by a P wave or QRS, so the pulse did not make the heart beat.'),
        ('What is undersensing?', 'The pacemaker misses the heart’s own beats and paces anyway, so spikes may appear inside the patient’s own QRS complexes.'),
        ('What does a magnet do to a pacemaker?', 'It usually switches the pacemaker to fixed-rate pacing. On an ICD, a magnet switches off shock therapy instead.'),
        ('How long does a pacemaker battery last?', 'The NHS says a pacemaker battery usually lasts 6 to 7 years.'),
        ('What are the types of pacemaker?', 'Single chamber (one lead), dual chamber (two leads) and biventricular (three leads).'),
        ('Which equipment helps check a pacemaker on ECG?', 'A 12-lead ECG with pacemaker detection and a bedside monitor. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.'),
    ],
    sources=[
        f'<a href="{L_PACE}" {S}>Pacemaker Rhythms: Normal Patterns</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_PMAL}" {S}>Pacemaker Malfunction</a> (LITFL ECG Library, Burns and Buttner, updated 24 October 2024)',
        f'<a href="{NHS_PM}" {S}>Pacemaker implantation</a> (NHS, next review due 30 March 2029)',
        f'<a href="{BHF_PM}" {S}>Pacemakers</a> (British Heart Foundation, checked 17 December 2026)',
    ],
    disclaimer=DISC,
    related=[
        rel('blog-heart-block-ecg-first-second-third-degree.html', 'Heart Block ECG', 'Heart Block on ECG'),
        rel('blog-sinus-bradycardia-sinus-arrhythmia-ecg.html', 'Sinus Bradycardia ECG', 'Sinus Bradycardia and Arrhythmia'),
        rel('blog-ecg-patterns-vt-svt-lbbb.html', 'ECG Patterns', 'ECG Patterns: VT, SVT, LBBB'),
        rel('blog-ecg-paper-grid-speed-calibration.html', 'ECG Paper', 'ECG Paper Explained'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines and patient monitors.',
)

GUIDES += [PC, DG, PM]
