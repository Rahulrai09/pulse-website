L_T = 'https://litfl.com/t-wave-ecg-library/'
L_WEL = 'https://litfl.com/wellens-syndrome-ecg-library/'
L_HYPO = 'https://litfl.com/hypokalaemia-ecg-library/'
L_PVC = 'https://litfl.com/premature-ventricular-complex-pvc-ecg-library/'
L_PAC = 'https://litfl.com/premature-atrial-complex-pac/'
L_VT = 'https://litfl.com/ventricular-tachycardia-monomorphic-ecg-library/'

ECG12 = A('/critical-care/12-channel-ecg-machine/', 'Pulse 12-channel ECG machine')
ECG3 = A('/critical-care/3-channel-ecg-machine/', '3-channel ECG machine')
MON7 = A('/critical-care/7-para-patient-monitor/', '7-para patient monitor')
DISC = 'This guide is general information for learning, not medical advice. ECGs must be interpreted by a qualified doctor alongside symptoms and tests.'

# ---------------------------------------------------------------- T WAVE
TW = dict(file='blog-t-wave-ecg-inverted-tall-abnormal.html', banner='T Wave ECG',
    date_iso='2026-12-13', date_txt='December 13, 2026',
    topic='T Wave on ECG',
    title='T Wave on ECG: Inverted, Tall and Abnormal T Waves | Pulse',
    desc='What a normal T wave looks like on an ECG, and what tall, peaked, inverted, biphasic and flat T waves can mean, including Wellens syndrome.',
    h1='T Wave on ECG: Normal, Tall, Inverted and Abnormal T Waves',
    deck='The T wave shows the heart muscle resetting after each beat. Here is what a normal T wave looks like, and what each kind of abnormal T wave can point to.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('The <strong>T wave</strong> is the bump after each QRS on an ECG and shows the ventricles recovering (repolarising). '
             'It is normally <strong>upright in all leads except aVR and V1</strong>, under 5 mm tall in the limb leads and under 10 mm in the chest leads. '
             '<strong>Tall, narrow, peaked</strong> T waves suggest high potassium; <strong>broad hyperacute</strong> T waves can be an early heart attack; '
             '<strong>deep, symmetrical inversion</strong> can mean ischaemia; flat T waves are non-specific. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and patient monitors.'),
    body=f'''  <h2 id="at-a-glance">T Wave Changes at a Glance</h2>
  {table(['T wave', 'What it looks like', 'Common causes'], [
        ['Normal', 'Upright in all leads except aVR and V1; under 5 mm (limb) and 10 mm (chest)', 'Normal ventricular recovery'],
        ['Peaked', 'Tall, narrow, pointed and symmetrical', 'High potassium (hyperkalaemia)'],
        ['Hyperacute', 'Broad, tall and asymmetrical', 'Very early heart attack (STEMI), Prinzmetal angina'],
        ['Inverted', 'Points downward', 'Normal in some leads; ischaemia, bundle branch block, hypertrophy, lung clot and more'],
        ['Biphasic', 'Half up, half down', 'Ischaemia (up then down) or low potassium (down then up)'],
        ['Flat', 'Low or almost absent', 'Non-specific; ischaemia or low potassium'],
  ])}
  <p>All figures in this guide come from the LITFL ECG Library (Burns; Cadogan and Buttner). For the other ECG waves and intervals, see {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')}.</p>

  <h2 id="normal">What Is a Normal T Wave?</h2>
  <p>Each heartbeat on an ECG has a P wave, a QRS complex and a T wave. The T wave comes after the QRS and shows the ventricles recovering electrically (repolarisation) before the next beat. LITFL describes a normal T wave as:</p>
  <ul>
    <li><strong>Upright</strong> in all leads except aVR and V1.</li>
    <li><strong>Under 5 mm</strong> tall in the limb leads.</li>
    <li><strong>Under 10 mm</strong> tall in the chest (precordial) leads; LITFL gives 10 mm for men and 8 mm for women.</li>
  </ul>
  <p>The length of the T wave is linked to the QT interval, so a long, drawn-out T wave often goes with a long QT.</p>

  <h2 id="tall">Tall and Peaked T Waves</h2>
  <p><strong>Peaked T waves</strong> are tall, narrow and symmetrical, with a pointed tip. LITFL describes them as typical of <strong>high potassium (hyperkalaemia)</strong>, a common problem in kidney failure and dialysis patients.</p>
  <p><strong>Hyperacute T waves</strong> are different: broad, tall and lopsided. They can appear in the first minutes of a heart attack (STEMI), often before the ST segment rises or Q waves form. LITFL notes they can look normal if the QRS before them is small, so their size should be judged against the QRS. A tall or new upright T wave in V1 is also abnormal and can point to coronary disease or, if new, acute ischaemia.</p>
<!--MID-->

  <h2 id="inverted">Inverted T Waves</h2>
  <p>An inverted T wave points downward. It is not always a problem. LITFL lists these normal findings:</p>
  <ul>
    <li>An inverted T in <strong>aVR and V1</strong> is normal.</li>
    <li>An inverted T in <strong>lead III</strong> alone is a normal variant.</li>
    <li>In <strong>children</strong>, inversion in V1 to V3 is normal.</li>
    <li>The <strong>persistent juvenile pattern</strong>: shallow inversion, under 3 mm, in V1 to V3, which can last into adulthood.</li>
  </ul>
  <p>Inversion is more worrying when it is <strong>deep (over 3 mm) and symmetrical</strong>, or <strong>new</strong> compared with an old ECG; LITFL says new inversion is always abnormal. Causes include:</p>
  {table(['Cause', 'Where the inversion usually shows'], [
        ['Ischaemia or old heart attack', 'By territory: inferior II, III, aVF; lateral I, aVL, V5-6; anterior V2-6'],
        ['Left bundle branch block', 'I, aVL, V5-6'],
        ['Right bundle branch block', 'V1-3'],
        ['Left ventricular hypertrophy (strain)', 'Lateral leads'],
        ['Right ventricular hypertrophy, pulmonary embolism', 'V1-3 and inferior leads'],
        ['Hypertrophic cardiomyopathy', 'Deep inversion across the chest leads'],
        ['Raised pressure in the skull (e.g. brain bleed)', 'Widespread, deep, oddly shaped inversion'],
  ])}
  <p>LITFL adds that inversion that comes and goes points to active ischaemia, while fixed inversion usually follows an old heart attack, often with Q waves. For the bundle branch and hypertrophy patterns, see {A('/blog-lvh-rvh-rbbb-ecg-criteria.html', 'LVH, RVH and RBBB')}; for lung clots, see {A('/blog-pulmonary-embolism-ecg.html', 'pulmonary embolism on ECG')}.</p>

  <h2 id="wellens">Wellens Syndrome</h2>
  <p>Wellens syndrome is a T wave pattern that matters even when the patient feels fine. It shows <strong>deep or biphasic T waves in V2 and V3</strong> in someone with recent chest pain, while the ST segment is flat or barely raised and there are no Q waves. LITFL describes two types:</p>
  <ul>
    <li><strong>Type A</strong>, biphasic (up then down): about 25% of cases.</li>
    <li><strong>Type B</strong>, deep and symmetrical inversion: about 75% of cases.</li>
  </ul>
  <p>The pattern is highly specific for a <strong>critical narrowing of the left anterior descending (LAD) artery</strong>. LITFL warns that these patients are at very high risk of a large anterior heart attack within days to weeks, that stress testing can trigger a heart attack or cardiac arrest, and that they usually need an angiogram rather than medicines alone. See {A('/blog-angiogram-vs-angioplasty.html', 'angiogram vs angioplasty')}.</p>

  <h2 id="biphasic-flat">Biphasic and Flat T Waves</h2>
  <ul>
    <li><strong>Biphasic T waves</strong> have two parts. In ischaemia the T wave goes up then down; in low potassium it goes down then up.</li>
    <li><strong>Flat T waves</strong> are non-specific. If they appear in neighbouring leads or change over time, they may mean ischaemia; if they are everywhere, a salt imbalance such as low potassium is more likely, often with U waves in V2 and V3. See {A('/blog-hypokalemia-ecg-u-wave.html', 'hypokalemia and the U wave')}.</li>
    <li><strong>Camel hump T waves</strong> have two peaks, caused by a U wave or a P wave hidden in the T wave.</li>
  </ul>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Always compare with an old ECG; a new change matters more than the shape alone.</li>
    <li>Check which leads are affected and whether they sit next to each other.</li>
    <li>Look at the QRS too: bundle branch block and hypertrophy change the T wave on their own.</li>
    <li>Check potassium in kidney and dialysis patients with tall or flat T waves.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>T wave changes are easiest to judge on a clean 12-lead ECG compared with earlier tracings, and patients with chest pain need repeat ECGs and monitoring. Pulse supplies ECG machines and patient monitors; see the {ECG12} and the {MON7}. Compare with {A('/blog-ecg-patterns-vt-svt-lbbb.html', 'other ECG patterns')}.</p>''',
    facts=[
        'A normal T wave is upright in all leads except aVR and V1, under 5 mm in limb leads and under 10 mm in chest leads.',
        'Tall, narrow, peaked T waves are typical of high potassium.',
        'Broad hyperacute T waves can be the first sign of a heart attack.',
        'Deep (over 3 mm), symmetrical or new T wave inversion is abnormal; inversion in aVR, V1 and lead III can be normal.',
        'Wellens syndrome (T wave changes in V2-3) points to a critical LAD narrowing; Type B makes up about 75% of cases.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.',
    ],
    faqs=[
        ('What is the T wave on an ECG?', 'The wave after each QRS complex. It shows the ventricles recovering electrically (repolarising) before the next beat.'),
        ('What is a normal T wave?', 'Upright in all leads except aVR and V1, under 5 mm tall in the limb leads and under 10 mm in the chest leads.'),
        ('What does an inverted T wave mean?', 'It can be normal in aVR, V1, lead III and in children. Deep, symmetrical or new inversion can mean ischaemia, bundle branch block, hypertrophy, a lung clot or raised pressure in the skull.'),
        ('Is T wave inversion always serious?', 'No. Shallow inversion in V1 to V3 can be a normal juvenile pattern, and inversion in lead III alone is a normal variant. New inversion compared with an old ECG is always abnormal.'),
        ('What do tall T waves mean?', 'Tall, narrow, peaked T waves suggest high potassium. Broad, tall, lopsided (hyperacute) T waves can be an early heart attack.'),
        ('What is a hyperacute T wave?', 'A broad, tall, asymmetrical T wave seen in the first stage of a heart attack, often before the ST segment rises.'),
        ('What is a peaked T wave?', 'A tall, narrow, pointed, symmetrical T wave, typical of high potassium (hyperkalaemia).'),
        ('What does a flat T wave mean?', 'It is non-specific. In neighbouring leads it may mean ischaemia; across all leads it often points to low potassium.'),
        ('What is a biphasic T wave?', 'A T wave with an upward and a downward part. Up then down suggests ischaemia; down then up suggests low potassium.'),
        ('What is Wellens syndrome?', 'Deep or biphasic T waves in V2 and V3 after recent chest pain. It points to a critical narrowing of the LAD artery and a high risk of a large heart attack.'),
        ('Can T wave changes be normal?', 'Yes. Inverted T waves in aVR and V1, in lead III alone, and in V1 to V3 in children are normal.'),
        ('Which leads show T wave inversion in a heart attack?', 'It depends on the area: II, III and aVF for inferior; I, aVL, V5 and V6 for lateral; V2 to V6 for anterior.'),
        ('Can low potassium change the T wave?', 'Yes. Low potassium flattens the T wave and brings out U waves, especially in V2 and V3.'),
        ('Which equipment helps check T wave changes?', 'A 12-lead ECG compared with earlier tracings, plus a bedside monitor for chest pain patients. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.'),
    ],
    sources=[
        f'<a href="{L_T}" {S}>T wave</a> (LITFL ECG Library, Burns, updated 24 September 2026)',
        f'<a href="{L_WEL}" {S}>Wellens Syndrome</a> (LITFL ECG Library, Cadogan and Buttner, updated 8 September 2021)',
        f'<a href="{L_HYPO}" {S}>Hypokalaemia</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
    ],
    disclaimer=DISC,
    related=[
        rel('blog-ecg-normal-values-pr-qrs-qt.html', 'ECG Normal Values', 'ECG Normal Values'),
        rel('blog-hypokalemia-ecg-u-wave.html', 'Hypokalemia ECG U Wave', 'Hypokalemia and the U Wave'),
        rel('blog-heart-attack-location-ecg-inferior-anterior.html', 'Heart Attack Location on ECG', 'Heart Attack Location on ECG'),
        rel('blog-pulmonary-embolism-ecg.html', 'Pulmonary Embolism ECG', 'Pulmonary Embolism on ECG'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines and patient monitors.',
)

# ---------------------------------------------------------------- PVC
PV = dict(file='blog-pvc-vpc-ecg-ectopic-beats.html', banner='PVC ECG',
    date_iso='2026-12-13', date_txt='December 13, 2026',
    topic='PVC and VPC on ECG',
    title='PVC (VPC) on ECG: Ectopic Beats, Bigeminy and More | Pulse',
    desc='How a PVC (VPC) looks on an ECG, how it differs from a PAC, what bigeminy, trigeminy and couplets mean, common causes and when extra beats matter.',
    h1='PVC (VPC) on ECG: Ventricular Ectopic Beats Explained',
    deck='Extra or "skipped" heartbeats are common. Here is how ventricular and atrial ectopic beats look on an ECG, what the patterns mean, and when they need a closer look.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('A <strong>PVC</strong> (premature ventricular complex, also called VPC or ventricular ectopic) is an early beat from the ventricles. '
             'On an ECG it shows as an early, <strong>broad QRS (120 ms or more)</strong> with no P wave before it, usually followed by a <strong>full compensatory pause</strong>. '
             'PVCs are usually harmless, but very frequent ones, runs of three or more, or PVCs with a long QT need a doctor&rsquo;s review. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and patient monitors.'),
    body=f'''  <h2 id="at-a-glance">PVC vs PAC at a Glance</h2>
  {table(['Feature', 'PVC / VPC (ventricular)', 'PAC / APC (atrial)'], [
        ['Where it starts', 'A spot in the ventricles', 'A spot in the atria'],
        ['P wave', 'None before the QRS', 'An early, odd-shaped P wave'],
        ['QRS', 'Broad, 120 ms or more, odd shape', 'Usually normal, under 120 ms'],
        ['Pause after', 'Usually a full compensatory pause', 'A pause that is not a full compensatory one'],
        ['Usually', 'Harmless', 'Harmless'],
  ])}
  <p>The features in this guide come from the LITFL ECG Library (Burns and Buttner, pages updated October 2024). See also {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')}.</p>

  <h2 id="what-is">What Is a PVC (VPC)?</h2>
  <p>A PVC is a heartbeat that starts early from an &ldquo;ectopic&rdquo; spot in the ventricles instead of the heart&rsquo;s normal pacemaker. It has many names: premature ventricular complex (PVC), ventricular premature complex (VPC), ventricular ectopic, extrasystole or premature beat. Frequent PVCs can be felt as palpitations or a skipped beat.</p>

  <h2 id="ecg-features">How a PVC Looks on an ECG</h2>
  <ul>
    <li>The beat comes <strong>earlier</strong> than the next normal beat would.</li>
    <li>The QRS is <strong>broad (120 ms or more)</strong> and an odd shape, because the signal spreads slowly through the muscle.</li>
    <li>There is <strong>no P wave</strong> before it.</li>
    <li>The ST segment and T wave point the <strong>opposite way</strong> to the QRS.</li>
    <li>It is usually followed by a <strong>full compensatory pause</strong>: the gap between the beats either side of the PVC is twice a normal R-R gap.</li>
    <li>Sometimes the signal travels back to the atria, giving an inverted P wave after the QRS.</li>
  </ul>
  <p>The shape can hint at the origin. LITFL notes that a PVC from the right ventricle looks like left bundle branch block (deep S wave in V1), and one from the left ventricle looks like right bundle branch block (tall R wave in V1).</p>
<!--MID-->

  <h2 id="patterns">Bigeminy, Trigeminy, Couplets and Runs</h2>
  {table(['Term', 'Meaning'], [
        ['Bigeminy', 'Every other beat is a PVC'],
        ['Trigeminy', 'Every third beat is a PVC'],
        ['Quadrigeminy', 'Every fourth beat is a PVC'],
        ['Couplet', 'Two PVCs in a row'],
        ['Non-sustained VT (NSVT)', 'Three to 30 PVCs in a row at over 100 a minute'],
        ['Unifocal', 'All PVCs look the same (one source)'],
        ['Multifocal', 'PVCs of two or more shapes (more than one source)'],
  ])}
  <p>LITFL defines <strong>frequent PVCs</strong> as more than 5 a minute on a routine ECG, or more than 10 to 30 an hour on a Holter recording. Ventricular tachycardia is called sustained when it lasts over 30 seconds or needs treatment because the patient becomes unstable; see {A('/blog-ecg-patterns-vt-svt-lbbb.html', 'VT and SVT on ECG')}.</p>

  <h2 id="causes">What Causes PVCs?</h2>
  <p>LITFL lists these common triggers:</p>
  <ul>
    <li>Anxiety and stress.</li>
    <li>Too much caffeine.</li>
    <li>Stimulant medicines, including asthma inhalers (beta-agonists).</li>
    <li>Low potassium or low magnesium; see {A('/blog-hypokalemia-ecg-u-wave.html', 'hypokalemia on ECG')}.</li>
    <li>Digoxin toxicity.</li>
    <li>Reduced blood flow to the heart (ischaemia).</li>
  </ul>

  <h2 id="when-serious">When Do PVCs Matter?</h2>
  <p>LITFL describes PVCs as usually a normal finding that needs no tests or treatment. Frequent ones can cause palpitations. They matter more:</p>
  <ul>
    <li>When the <strong>QT interval is long</strong>, because a PVC landing on the T wave (&ldquo;R on T&rdquo;) can trigger a dangerous rhythm called torsades de pointes.</li>
    <li>In people with <strong>heart disease</strong>, such as a past heart attack or WPW, where a PVC can set off a fast re-entrant rhythm.</li>
    <li>When they come in <strong>runs of three or more</strong> (non-sustained VT).</li>
  </ul>
  <p>We suggest seeing a doctor if extra beats come with chest pain, fainting, breathlessness or a known heart condition.</p>

  <h2 id="pac">PAC (APC): The Atrial Version</h2>
  <p>A premature atrial complex starts early from the atria. LITFL notes it shows an <strong>odd-shaped early P wave</strong>, usually followed by a <strong>normal, narrow QRS</strong>, and the pause after it is not a full compensatory pause. A very early PAC can be conducted with a wide QRS that looks like a PVC, but the P wave before it gives it away. A &ldquo;blocked&rdquo; PAC is an early P wave with no QRS after it. Like PVCs, PACs are usually harmless, though in some hearts they can trigger atrial fibrillation or flutter; see {A('/blog-atrial-flutter-wpw-brugada-ecg.html', 'AF, flutter and WPW')}.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Look for a P wave before the early beat: present suggests PAC, absent suggests PVC.</li>
    <li>Measure the pause: a full compensatory pause suggests PVC.</li>
    <li>Count how many PVCs appear on a long rhythm strip, and note any runs.</li>
    <li>Check the QT interval, potassium and magnesium.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>A 10-second 12-lead ECG may catch only a few ectopic beats; bedside monitors with arrhythmia alarms show how often they happen. Pulse supplies ECG machines and patient monitors; see the {ECG3} and the {MON7}.</p>''',
    facts=[
        'A PVC (VPC) is an early beat from the ventricles with a broad QRS of 120 ms or more and no P wave before it.',
        'A PVC is usually followed by a full compensatory pause; a PAC is not.',
        'Bigeminy means every other beat is a PVC; three to 30 PVCs in a row at over 100 a minute is non-sustained VT.',
        'Frequent PVCs are more than 5 a minute on a routine ECG.',
        'PVCs are usually harmless but matter with a long QT or heart disease.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.',
    ],
    faqs=[
        ('What is a PVC on ECG?', 'A premature ventricular complex: an early heartbeat from the ventricles, seen as an early, broad QRS with no P wave before it.'),
        ('What is VPC in ECG?', 'VPC (ventricular premature complex) is another name for a PVC. Both mean an early beat from the ventricles.'),
        ('Are PVCs dangerous?', 'Usually not. They matter more with a long QT, heart disease, runs of three or more, or symptoms such as fainting or chest pain.'),
        ('What is a compensatory pause?', 'The gap after a PVC. In a full compensatory pause, the beats either side of the PVC are two normal R-R gaps apart.'),
        ('What is ventricular bigeminy?', 'A pattern where every other beat is a PVC. Trigeminy is every third beat and quadrigeminy every fourth.'),
        ('What is a PVC couplet?', 'Two PVCs in a row.'),
        ('When do PVCs become VT?', 'Three or more PVCs in a row at over 100 a minute is ventricular tachycardia. Under 30 seconds and stopping on its own, it is called non-sustained VT.'),
        ('How many PVCs are too many?', 'LITFL calls more than 5 a minute on a routine ECG, or more than 10 to 30 an hour on a Holter, frequent PVCs.'),
        ('What causes PVCs?', 'Anxiety, caffeine, stimulant medicines including asthma inhalers, low potassium or magnesium, digoxin toxicity and reduced blood flow to the heart.'),
        ('What is the difference between PVC and PAC?', 'A PVC starts in the ventricles: broad QRS, no P wave, full compensatory pause. A PAC starts in the atria: early odd P wave, usually a narrow QRS, and a pause that is not a full compensatory one.'),
        ('What is a multifocal PVC?', 'PVCs of two or more different shapes, meaning they come from more than one spot in the ventricles.'),
        ('What is R on T?', 'A PVC that lands on the T wave of the beat before. With a long QT, it can trigger torsades de pointes.'),
        ('What does an ectopic beat feel like?', 'Frequent ectopic beats can be felt as palpitations or a sense of a skipped beat.'),
        ('Which equipment helps detect PVCs?', 'A 12-lead ECG with a rhythm strip and a bedside monitor with arrhythmia alarms. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.'),
    ],
    sources=[
        f'<a href="{L_PVC}" {S}>Premature Ventricular Complex (PVC)</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_PAC}" {S}>Premature Atrial Complex (PAC)</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_VT}" {S}>Ventricular Tachycardia: Monomorphic VT</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
    ],
    disclaimer=DISC,
    related=[
        rel('blog-ecg-patterns-vt-svt-lbbb.html', 'ECG Patterns', 'ECG Patterns: VT, SVT, LBBB'),
        rel('blog-atrial-flutter-wpw-brugada-ecg.html', 'Atrial Flutter WPW Brugada ECG', 'AF, Flutter, WPW and Brugada'),
        rel('blog-hypokalemia-ecg-u-wave.html', 'Hypokalemia ECG U Wave', 'Hypokalemia and the U Wave'),
        rel('blog-t-wave-ecg-inverted-tall-abnormal.html', 'T Wave ECG', 'T Wave on ECG'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines and patient monitors.',
)

GUIDES += [TW, PV]
