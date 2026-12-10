L_AF = 'https://litfl.com/atrial-fibrillation-ecg-library/'
L_FL = 'https://litfl.com/atrial-flutter-ecg-library/'
L_PRE = 'https://litfl.com/pre-excitation-syndromes-ecg-library/'
L_BRU = 'https://litfl.com/brugada-syndrome-ecg-library/'
L_LVH = 'https://litfl.com/left-ventricular-hypertrophy-lvh-ecg-library/'
L_RVH = 'https://litfl.com/right-ventricular-hypertrophy-rvh-ecg-library/'
L_RBBB = 'https://litfl.com/right-bundle-branch-block-rbbb-ecg-library/'
L_INF = 'https://litfl.com/inferior-stemi-ecg-library/'
L_ANT = 'https://litfl.com/anterior-myocardial-infarction-ecg-library/'
L_POST = 'https://litfl.com/posterior-myocardial-infarction-ecg-library/'
UDMI = 'https://www.ahajournals.org/doi/10.1161/CIR.0000000000000617'

ECGM = "{A('/critical-care/12-channel-ecg-machine/', 'Pulse 12-channel ECG machine')}"

# ---------------------------------------------------------------- AF, FLUTTER, WPW, BRUGADA
ARR = dict(file='blog-atrial-flutter-wpw-brugada-ecg.html', banner='Atrial Flutter WPW Brugada ECG',
    date_iso='2026-12-10', date_txt='December 10, 2026',
    topic='Atrial Flutter, WPW and Brugada ECG',
    title='Atrial Fibrillation, Flutter, WPW, Brugada ECG | Pulse',
    desc='How atrial fibrillation, atrial flutter, WPW and Brugada syndrome look on a 12-lead ECG: the key signs, rates and criteria, and why each one matters.',
    h1='ECG in Atrial Fibrillation, Atrial Flutter, WPW and Brugada',
    deck='Four rhythm patterns that every ECG reader should know: two common ones (atrial fibrillation and flutter) and two rarer ones that matter because they can cause sudden collapse (WPW and Brugada).',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('On a 12-lead ECG, <strong>atrial fibrillation</strong> is an irregularly irregular rhythm with no P waves; <strong>atrial flutter</strong> shows sawtooth waves at about 300 a minute, often with a regular pulse of about 150; <strong>WPW</strong> shows a short PR (under 120 ms) and a slurred delta wave; and <strong>Brugada type 1</strong> shows coved ST elevation over 2 mm in V1 to V3 with a negative T wave. '
             'A doctor must read these with the patient&rsquo;s symptoms. This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines.'),
    body=f'''  <h2 id="at-a-glance">The Four Patterns at a Glance</h2>
  {table(['Pattern', 'Rhythm', 'Key ECG sign'], [
        ['Atrial fibrillation (AF)', 'Irregularly irregular', 'No P waves; wavy baseline'],
        ['Atrial flutter', 'Often regular at about 150 a minute', 'Sawtooth flutter waves at about 300 a minute'],
        ['WPW (pre-excitation)', 'Usually normal sinus', 'Short PR, delta wave, wide QRS'],
        ['Brugada syndrome', 'Usually normal sinus', 'Coved ST elevation in V1 to V3'],
  ])}
  <p>New to ECGs? Start with {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')} and {A('/blog-ecg-patterns-vt-svt-lbbb.html', 'VT, SVT and LBBB patterns')}.</p>

  <h2 id="atrial-fibrillation">Atrial Fibrillation on ECG</h2>
  <p>In AF, the upper chambers quiver instead of beating. The LITFL ECG Library (Burns and Buttner) lists these signs:</p>
  <ul>
    <li><strong>Irregularly irregular</strong> rhythm, with no repeating pattern.</li>
    <li><strong>No P waves</strong> and no flat baseline.</li>
    <li>Fine or coarse <strong>fibrillatory waves</strong> (under or over 0.5 mm) that can look like P waves.</li>
    <li>QRS usually narrow, under 120 ms, unless there is a bundle branch block.</li>
  </ul>
  {table(['Type', 'Heart rate'], [
        ['AF with rapid ventricular response', 'Over 100 a minute'],
        ['Typical AF', 'About 110 to 160 a minute'],
        ['Slow AF', 'Under 60 a minute'],
  ])}
  <p>Common causes include high blood pressure, coronary disease, valve disease, thyroid overactivity, infections, alcohol and low potassium or magnesium.</p>
<!--MID-->

  <h2 id="atrial-flutter">Atrial Flutter on ECG</h2>
  <p>In flutter, a single circuit in the right atrium fires fast and regularly. According to the LITFL ECG Library:</p>
  <ul>
    <li>Atrial rate of about <strong>300 a minute</strong> (range 200 to 400), with no flat baseline.</li>
    <li><strong>Sawtooth waves</strong>, upside down in II, III and aVF in the common (anticlockwise) type, which makes up about 90%.</li>
    <li>With <strong>2:1 block</strong>, the pulse is about <strong>150 a minute</strong>. A very steady narrow-complex rhythm at 150 should raise suspicion of flutter.</li>
    <li>With variable block (2:1, 3:1, 4:1), the rhythm becomes irregular and can look like AF.</li>
  </ul>
  <p>Flutter waves are often hidden at 2:1. A vagal manoeuvre or adenosine may slow the heart for a moment and show the sawtooth waves, rather than stopping the rhythm.</p>

  <h2 id="af-vs-flutter">AF vs Atrial Flutter</h2>
  {table(['', 'Atrial fibrillation', 'Atrial flutter'], [
        ['Atrial activity', 'Chaotic, no clear waves', 'Organised sawtooth waves'],
        ['Atrial rate', 'Too fast to count', 'About 300 a minute'],
        ['Ventricular rhythm', 'Irregularly irregular', 'Regular with fixed block; irregular with variable block'],
        ['R-R intervals with variable block', 'No pattern', 'Multiples of the flutter cycle'],
  ])}

  <h2 id="wpw">WPW (Wolff-Parkinson-White) on ECG</h2>
  <p>In WPW, an extra electrical pathway lets the signal reach the ventricles early. The LITFL ECG Library (2021, updated August 2026) lists these signs in normal rhythm:</p>
  <ul>
    <li><strong>Short PR interval</strong>, under 120 ms.</li>
    <li><strong>Delta wave</strong>: a slurred, slow start to the QRS.</li>
    <li><strong>Wide QRS</strong>, over 110 ms.</li>
    <li>ST and T waves pointing the opposite way to the QRS.</li>
    <li>A <strong>pseudo-infarct pattern</strong> that can mimic an old heart attack, in up to 70% of patients.</li>
  </ul>
  <p><strong>Type A</strong> (left-sided pathway) shows positive delta waves in all chest leads; <strong>type B</strong> (right-sided) shows negative delta waves in V1 and V2. If AF or flutter develops, impulses can bypass the normal brake in the AV node, and LITFL notes that 1:1 flutter conduction is unstable and can turn into VF. This is why WPW with a fast irregular rhythm is treated as an emergency.</p>

  <h2 id="brugada">Brugada Syndrome on ECG</h2>
  <p>Brugada syndrome is an inherited condition that can cause sudden collapse in people with a normal heart structure. The LITFL ECG Library describes three ECG patterns:</p>
  {table(['Type', 'ECG pattern', 'Meaning'], [
        ['Type 1', 'Coved ST elevation over 2 mm in V1 to V3, then a negative T wave', 'The only pattern that can be diagnostic, with a supporting history'],
        ['Type 2', 'Saddleback ST elevation over 2 mm', 'Not diagnostic on its own'],
        ['Type 3', 'Type 1 or 2 shape with under 2 mm elevation', 'Not diagnostic on its own'],
  ])}
  <p>A type 1 pattern needs a supporting clinical finding, such as fainting, documented VF or polymorphic VT, or a family member who died suddenly under 45. <strong>Fever</strong>, some drugs (for example flecainide), cocaine, alcohol and potassium imbalance can unmask the pattern. LITFL reports that mean age at sudden death is 41, and that an ICD (implanted defibrillator) is the only proven treatment.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Look at regularity first: irregularly irregular suggests AF; regular at 150 suggests flutter until proven otherwise.</li>
    <li>Measure the PR interval in every ECG. A short PR with a slurred upstroke points to WPW.</li>
    <li>Check V1 and V2 closely for a coved ST shape, especially in a patient with fever and fainting.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Spotting a delta wave or a subtle Brugada shape needs a clean, full 12-lead tracing with correct V1 and V2 placement. Pulse supplies 3, 6 and 12-channel ECG machines; see the {ECGM} and {A('/blog-12-lead-ecg-electrode-placement.html', 'correct lead placement')}.</p>''',
    facts=[
        'Atrial fibrillation is irregularly irregular with no P waves; rapid ventricular response means over 100 a minute.',
        'Atrial flutter shows sawtooth waves at about 300 a minute; with 2:1 block the pulse is about 150.',
        'WPW shows a PR under 120 ms, a delta wave and a QRS over 110 ms.',
        'Brugada type 1 is coved ST elevation over 2 mm in V1 to V3 followed by a negative T wave.',
        'An ICD is the only proven treatment for Brugada syndrome.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies 3, 6 and 12-channel ECG machines.',
    ],
    faqs=[
        ('What does atrial fibrillation look like on an ECG?', 'An irregularly irregular rhythm with no P waves and a wavy baseline. The QRS is usually narrow.'),
        ('What does atrial flutter look like on an ECG?', 'Sawtooth flutter waves at about 300 a minute, best seen in II, III and aVF. With 2:1 block, the heart rate is about 150.'),
        ('What is the difference between atrial fibrillation and flutter on ECG?', 'AF has chaotic atrial activity and an irregularly irregular rhythm. Flutter has organised sawtooth waves and is often regular.'),
        ('What does WPW look like on an ECG?', 'A short PR interval under 120 ms, a slurred delta wave at the start of the QRS, and a QRS over 110 ms.'),
        ('What is a delta wave?', 'A slurred, slow rise at the start of the QRS, caused by early activation of the ventricles through an extra pathway in WPW.'),
        ('What does Brugada syndrome look like on an ECG?', 'Type 1 shows coved ST elevation over 2 mm in V1 to V3 followed by a negative T wave. Types 2 and 3 are not diagnostic on their own.'),
        ('Can fever cause a Brugada ECG pattern?', 'Yes. Fever is a known trigger that can unmask the Brugada pattern, as can some drugs, alcohol and potassium imbalance.'),
        ('Is Brugada syndrome dangerous?', 'It can cause sudden collapse in people with a structurally normal heart. An ICD is the only proven treatment for high-risk patients.'),
        ('What heart rate is AF with rapid ventricular response?', 'A ventricular rate above 100 a minute. AF most often runs at about 110 to 160 a minute.'),
        ('Why is a heart rate of 150 important in flutter?', 'Flutter at about 300 a minute with 2:1 block gives a steady rate of about 150. A regular narrow-complex rate of 150 should raise suspicion of flutter.'),
        ('What is the danger of AF with WPW?', 'Impulses can bypass the AV node and reach the ventricles very fast, which can turn into VF. It is treated as an emergency.'),
        ('What are type A and type B WPW?', 'Type A has a left-sided pathway with positive delta waves in all chest leads. Type B has a right-sided pathway with negative delta waves in V1 and V2.'),
        ('What causes atrial fibrillation?', 'Common causes include high blood pressure, coronary disease, valve disease, thyroid overactivity, infections, alcohol and low potassium or magnesium.'),
        ('Which ECG machine do clinics need to spot these patterns?', 'A 12-channel ECG machine records all 12 leads at once. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies 3, 6 and 12-channel ECG machines.'),
    ],
    sources=[
        f'<a href="{L_AF}" {S}>Atrial Fibrillation</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_FL}" {S}>Atrial Flutter</a> (LITFL ECG Library, accessed December 2026)',
        f'<a href="{L_PRE}" {S}>Pre-excitation Syndromes</a> (LITFL ECG Library, Burns and Buttner, updated 10 August 2026)',
        f'<a href="{L_BRU}" {S}>Brugada Syndrome</a> (LITFL ECG Library, accessed December 2026)',
    ],
    disclaimer='This guide is general information for learning, not medical advice. ECGs must be interpreted by a qualified doctor alongside symptoms and tests.',
    related=[
        rel('blog-ecg-patterns-vt-svt-lbbb.html', 'ECG Patterns', 'ECG Patterns: VT, SVT, LBBB'),
        rel('blog-ecg-normal-values-pr-qrs-qt.html', 'ECG Normal Values', 'ECG Normal Values'),
        rel('blog-abnormal-ecg-report-meaning.html', 'Abnormal ECG Report', 'Abnormal ECG Report'),
        rel('blog-12-lead-ecg-electrode-placement.html', '12-Lead ECG Electrode Placement', 'ECG Lead Placement'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines.',
)

# ---------------------------------------------------------------- LVH, RVH, RBBB
HYP = dict(file='blog-lvh-rvh-rbbb-ecg-criteria.html', banner='LVH RVH RBBB ECG',
    date_iso='2026-12-10', date_txt='December 10, 2026',
    topic='LVH, RVH and RBBB on ECG',
    title='LVH, RVH and RBBB on ECG: Criteria Explained | Pulse',
    desc='ECG criteria for left ventricular hypertrophy (Sokolow-Lyon, Cornell), right ventricular hypertrophy and right bundle branch block, with causes and limits.',
    h1='LVH, RVH and RBBB on ECG: Criteria and What They Mean',
    deck='Thick heart muscle and a slow right bundle both change the size and shape of the QRS. Here are the standard criteria for LVH, RVH and RBBB, and their limits.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('<strong>LVH on ECG</strong> is usually judged by voltage: <strong>Sokolow-Lyon</strong> (S in V1 plus R in V5 or V6 of 35 mm or more) or <strong>Cornell</strong> (R in aVL plus S in V3 over 28 mm in men, over 20 mm in women). <strong>RVH</strong> shows right axis deviation of +110&deg; or more and a dominant R in V1. <strong>RBBB</strong> shows a QRS over 120 ms with an M-shaped RSR&prime; in V1 to V3. '
             'The ECG often misses LVH, so an echo confirms it. This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines.'),
    body=f'''  <h2 id="at-a-glance">At a Glance</h2>
  {table(['Finding', 'Main ECG criteria', 'Common causes'], [
        ['LVH', 'Sokolow-Lyon 35 mm or more; Cornell over 28 mm (men) or 20 mm (women)', 'Often long-standing high blood pressure; echo confirms'],
        ['RVH', 'Right axis +110&deg; or more; R in V1 over 7 mm or R/S over 1', 'Pulmonary hypertension, lung disease, mitral stenosis'],
        ['RBBB', 'QRS over 120 ms; RSR&prime; in V1 to V3; wide S in I, V5, V6', 'Lung or heart disease; incomplete RBBB is a normal variant'],
  ])}
  <p>Measure in millimetres at the standard setting (10 mm per mV). See {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')} for normal QRS width and axis.</p>

  <h2 id="lvh">Left Ventricular Hypertrophy (LVH) on ECG</h2>
  <p>A thick left ventricle makes bigger electrical signals, so LVH criteria are mostly about voltage. The LITFL ECG Library lists:</p>
  {table(['Criterion', 'LVH if'], [
        ['Sokolow-Lyon', 'S in V1 + tallest R in V5 or V6 is 35 mm or more'],
        ['Cornell voltage', 'R in aVL + S in V3 is over 28 mm in men, over 20 mm in women'],
        ['Peguero-Lo Presti', 'Deepest S in any lead + S in V4 is 28 mm or more in men, 23 mm or more in women'],
        ['Cornell product', 'Cornell voltage &times; QRS duration over 2,440 mm&middot;ms'],
        ['Romhilt-Estes score', '5 points or more = definite; 4 = probable'],
  ])}
<!--MID-->
  <p><strong>LV strain pattern:</strong> ST depression and T wave inversion in the left-sided leads, such as V5 and V6. It supports LVH but is not required.</p>
  <p><strong>Limits:</strong> LITFL notes that these criteria are specific but <strong>not sensitive</strong>. A patient can have significant LVH on echo with a fairly normal ECG. Voltage should not be judged alone, and an echocardiogram or cardiac MRI is needed to confirm LVH. See {A('/blog-ecg-vs-echo.html', 'ECG vs echo')}.</p>

  <h2 id="rvh">Right Ventricular Hypertrophy (RVH) on ECG</h2>
  <p>According to the LITFL ECG Library (Burns and Buttner), RVH is suggested by:</p>
  <ul>
    <li><strong>Right axis deviation</strong> of +110&deg; or more.</li>
    <li><strong>Dominant R in V1:</strong> R over 7 mm, or R/S ratio above 1.</li>
    <li><strong>Dominant S in V5 or V6:</strong> S over 7 mm deep, or R/S ratio below 1.</li>
    <li>QRS under 120 ms, so the changes are not due to RBBB.</li>
  </ul>
  <p>Supporting signs include a tall, peaked P wave (P pulmonale), <strong>RV strain</strong> (ST depression and T inversion in V1 to V4 and the inferior leads), and deep S waves in the lateral leads. Causes include pulmonary hypertension, mitral stenosis, pulmonary embolism, long-term lung disease and congenital heart disease.</p>

  <h2 id="rbbb">Right Bundle Branch Block (RBBB) on ECG</h2>
  <p>In RBBB, the signal reaches the right ventricle late. The LITFL ECG Library lists these criteria:</p>
  <ul>
    <li><strong>QRS over 120 ms.</strong></li>
    <li><strong>RSR&prime; in V1 to V3</strong>, the &ldquo;M-shaped&rdquo; QRS. Sometimes V1 shows a broad single R or a qR instead.</li>
    <li><strong>Wide, slurred S wave</strong> in I, aVL, V5 and V6.</li>
    <li>ST depression or T inversion in V1 to V3 (this is expected).</li>
  </ul>
  <p>The axis stays normal in RBBB on its own. <strong>Incomplete RBBB</strong> has the RSR&prime; shape with a QRS under 120 ms; LITFL calls it a normal variant, common in children.</p>
  <p><strong>When RBBB matters:</strong> LITFL notes that a <strong>new</strong> RBBB in someone with chest pain is highly concerning for a blocked artery, because the right bundle is usually supplied by the LAD. Causes also include pulmonary embolism, coronary and rheumatic heart disease, atrial septal defect and myocarditis.</p>

  <h2 id="rbbb-vs-lbbb">RBBB vs LBBB</h2>
  {table(['', 'RBBB', 'LBBB'], [
        ['QRS width', 'Over 120 ms', '120 ms or more'],
        ['V1', 'RSR&prime; (M shape)', 'Deep S wave'],
        ['I, V5, V6', 'Wide slurred S', 'Broad notched R, no Q'],
  ])}
  <p>For LBBB in detail, see {A('/blog-ecg-patterns-vt-svt-lbbb.html', 'ECG patterns: VT, SVT and LBBB')}.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Check the calibration mark first. Voltage criteria only work at 10 mm per mV.</li>
    <li>Measure QRS width before applying LVH or RVH criteria. A wide QRS changes how voltage is read.</li>
    <li>Compare with an old ECG: a new bundle branch block matters more than an old one.</li>
    <li>Treat an LVH reading from the machine as a prompt for an echo, not a diagnosis (we suggest this for every printed LVH report).</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Voltage criteria depend on accurate gain and good electrode contact. Pulse supplies 3, 6 and 12-channel ECG machines; see the {ECGM}, the {A('/critical-care/6-channel-ecg-machine/', '6-channel ECG machine')} and {A('/blog-ecg-test-price-india.html', 'ECG test price in India')}.</p>''',
    facts=[
        'Sokolow-Lyon LVH: S in V1 plus R in V5 or V6 of 35 mm or more.',
        'Cornell LVH: R in aVL plus S in V3 over 28 mm in men or 20 mm in women.',
        'ECG criteria for LVH are specific but not sensitive; echo or MRI confirms it.',
        'RVH: right axis +110 degrees or more and R over 7 mm or R/S over 1 in V1.',
        'RBBB: QRS over 120 ms with an RSR prime in V1 to V3 and wide S in the lateral leads.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies 3, 6 and 12-channel ECG machines.',
    ],
    faqs=[
        ('What are the ECG criteria for LVH?', 'The most used are Sokolow-Lyon (S in V1 plus R in V5 or V6 of 35 mm or more) and Cornell (R in aVL plus S in V3 over 28 mm in men or 20 mm in women).'),
        ('What is the Sokolow-Lyon criterion?', 'LVH is suggested when the S wave in V1 plus the tallest R wave in V5 or V6 adds up to 35 mm or more.'),
        ('What is the Cornell criterion for LVH?', 'R in aVL plus S in V3 over 28 mm in men or over 20 mm in women.'),
        ('Can an ECG miss LVH?', 'Yes. ECG criteria are specific but not sensitive, so significant LVH can show a fairly normal ECG. An echo confirms it.'),
        ('What is the LV strain pattern?', 'ST depression and T wave inversion in the left-sided leads, such as V5 and V6. It supports LVH but is not required.'),
        ('What are the ECG criteria for RVH?', 'Right axis deviation of +110 degrees or more, a dominant R in V1 (over 7 mm or R/S over 1) and a dominant S in V5 or V6, with a QRS under 120 ms.'),
        ('What causes RVH?', 'Pulmonary hypertension, mitral stenosis, pulmonary embolism, long-term lung disease and congenital heart disease.'),
        ('What does RBBB look like on an ECG?', 'A QRS over 120 ms, an M-shaped RSR prime in V1 to V3, and a wide, slurred S wave in I, aVL, V5 and V6.'),
        ('Is RBBB dangerous?', 'It depends on the cause. Incomplete RBBB is a normal variant, but a new RBBB with chest pain is concerning for a blocked heart artery and needs urgent review.'),
        ('What is incomplete RBBB?', 'An RSR prime shape in V1 to V3 with a QRS under 120 ms. It is a normal variant, common in children.'),
        ('What is the difference between RBBB and LBBB?', 'RBBB shows an M-shaped RSR prime in V1 and wide S waves on the left. LBBB shows a deep S in V1 and broad notched R waves in I, V5 and V6.'),
        ('Does LVH on ECG mean heart disease?', 'It suggests a thick heart muscle, often from high blood pressure. An echo is needed to confirm it and find the cause.'),
        ('What voltage setting is used to measure LVH?', 'The standard 10 mm per mV. Check the calibration mark before applying any voltage criteria.'),
        ('Which ECG machine is used for LVH and bundle branch blocks?', 'A 12-lead ECG machine. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies 3, 6 and 12-channel ECG machines.'),
    ],
    sources=[
        f'<a href="{L_LVH}" {S}>Left Ventricular Hypertrophy (LVH)</a> (LITFL ECG Library, accessed December 2026)',
        f'<a href="{L_RVH}" {S}>Right Ventricular Hypertrophy (RVH)</a> (LITFL ECG Library, Burns and Buttner, 1 August 2018)',
        f'<a href="{L_RBBB}" {S}>Right Bundle Branch Block (RBBB)</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
    ],
    disclaimer='This guide is general information for learning, not medical advice. ECGs must be interpreted by a qualified doctor alongside symptoms and tests.',
    related=[
        rel('blog-ecg-patterns-vt-svt-lbbb.html', 'ECG Patterns', 'ECG Patterns: VT, SVT, LBBB'),
        rel('blog-ecg-vs-echo.html', 'ECG vs Echo', 'ECG vs Echo'),
        rel('blog-ecg-normal-values-pr-qrs-qt.html', 'ECG Normal Values', 'ECG Normal Values'),
        rel('blog-ejection-fraction-normal-range.html', 'Ejection Fraction', 'Ejection Fraction Normal Range'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines.',
)

# ---------------------------------------------------------------- MI LOCATION
MIL = dict(file='blog-heart-attack-location-ecg-inferior-anterior.html', banner='Heart Attack Location on ECG',
    date_iso='2026-12-10', date_txt='December 10, 2026',
    topic='Heart Attack Location on ECG',
    title='Inferior, Anterior (LAD), Posterior MI on ECG | Pulse',
    desc='How to tell where a heart attack is on an ECG: inferior wall MI, anterior (LAD) MI, lateral and posterior MI, the leads involved and the likely artery.',
    h1='Heart Attack Location on ECG: Inferior, Anterior and Posterior MI',
    deck='The leads that show ST elevation point to the part of the heart that is affected, and often to the blocked artery. Here is the map, with the warning signs for each.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('On an ECG, <strong>ST elevation in II, III and aVF</strong> means an <strong>inferior wall MI</strong> (usually the right coronary artery); <strong>V1 to V4 or V1 to V6</strong> means an <strong>anterior MI</strong> (the LAD artery); <strong>I, aVL, V5 and V6</strong> means a <strong>lateral MI</strong>; and ST depression in V1 to V3 with tall R waves suggests a <strong>posterior MI</strong>, confirmed with leads V7 to V9. '
             'Anterior MI carries the worst outlook. This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and cath lab devices.'),
    body=f'''  <h2 id="map">The ECG Map of the Heart</h2>
  {table(['Location', 'Leads with ST elevation', 'Usual artery'], [
        ['Inferior', 'II, III, aVF', 'Right coronary (about 80%) or circumflex (about 18%)'],
        ['Septal', 'V1, V2', 'LAD'],
        ['Anterior', 'V2 to V5', 'LAD'],
        ['Anteroseptal', 'V1 to V4', 'LAD'],
        ['Anterolateral', 'V3 to V6, I, aVL', 'LAD'],
        ['Extensive anterior', 'V1 to V6, I, aVL', 'Proximal LAD'],
        ['Posterior', 'ST depression V1 to V3; ST elevation V7 to V9', 'Usually seen with an inferior or lateral MI'],
  ])}
  <p>Leads and arteries are from the LITFL ECG Library. ST elevation must reach the cut-offs in the Fourth Universal Definition of Myocardial Infarction (2018): at least 1 mm in 2 neighbouring leads, with higher cut-offs in V2 and V3. See {A('/blog-ecg-patterns-vt-svt-lbbb.html', 'ST elevation criteria')}.</p>

  <h2 id="inferior">Inferior Wall MI on ECG</h2>
  <p>According to the LITFL ECG Library:</p>
  <ul>
    <li><strong>ST elevation in II, III and aVF</strong>, sometimes preceded by tall, hyperacute T waves.</li>
    <li><strong>Reciprocal ST depression in aVL</strong>, the most sensitive clue; subtle inferior MIs often show it.</li>
    <li><strong>Right coronary artery</strong> in about 80%: ST elevation in III greater than II, ST depression in lead I.</li>
    <li><strong>Circumflex artery</strong> in about 18%: ST elevation in II equal to III, with lateral ST elevation.</li>
  </ul>
  <p><strong>Right ventricular involvement</strong> occurs in about 40% of inferior MIs. Right-sided lead V4R helps show it. Nitrates can cause a severe drop in blood pressure in these patients, so they are used with caution. Second or third-degree heart block occurs in about 20%, usually short-lived. In-hospital death is about 2 to 9%, generally lower than in anterior MI.</p>
<!--MID-->

  <h2 id="anterior">Anterior (LAD) MI on ECG</h2>
  <p>An anterior MI usually means the <strong>left anterior descending (LAD)</strong> artery is blocked. The LITFL ECG Library (Burns and Buttner) lists ST elevation with Q waves in V1 to V6, often after hyperacute T waves, with reciprocal ST depression in III and aVF.</p>
  <p><strong>Signs of a high (proximal) LAD block:</strong></p>
  <ul>
    <li>Before the first septal branch: ST elevation in aVR, ST elevation in V1 over 2.5 mm, a new complete RBBB, ST depression in V5.</li>
    <li>Before the first diagonal branch: ST elevation or Q waves in I and aVL, with ST depression of 1 mm or more in II, III or aVF.</li>
  </ul>
  {table(['Outcome', 'Anterior MI', 'Inferior MI'], [
        ['In-hospital death', '11.9%', '2.8%'],
        ['Total death', '27%', '11%'],
        ['Heart failure', '41%', '15%'],
        ['Ejection fraction at admission', '38%', '55%'],
  ])}
  <p>Figures from the study cited by LITFL. Anterior MI has the poorest outlook of all locations, because a larger area of muscle is affected. See {A('/blog-ejection-fraction-normal-range.html', 'ejection fraction normal range')}.</p>

  <h2 id="lad-warnings">LAD Warning Patterns: Wellens and de Winter</h2>
  <ul>
    <li><strong>Wellens syndrome:</strong> deep or biphasic T waves in V2 and V3, often after chest pain has settled. It points to a critical narrowing of the proximal LAD and a warning of a large anterior MI.</li>
    <li><strong>De Winter T waves:</strong> upsloping ST depression with tall, peaked T waves across the chest leads. LITFL calls it a STEMI equivalent for a blocked LAD, even without ST elevation.</li>
  </ul>

  <h2 id="lateral">Lateral MI on ECG</h2>
  <p>A lateral MI shows ST elevation in I and aVL (high lateral) and V5 to V6 (low lateral). In the LITFL map, anterolateral MI (V3 to V6, I, aVL) is part of the LAD pattern. In an inferior MI, added lateral ST elevation in I, aVL or V5 to V6 points to the circumflex artery rather than the right coronary artery.</p>

  <h2 id="posterior">Posterior MI on ECG</h2>
  <p>The standard 12 leads do not face the back of the heart, so a posterior MI shows up as a mirror image in V1 to V3. The LITFL ECG Library lists:</p>
  <ul>
    <li>Horizontal <strong>ST depression</strong> in V1 to V3.</li>
    <li><strong>Tall, broad R waves</strong> and upright T waves in V1 to V3; R/S ratio over 1 in V2.</li>
    <li><strong>Posterior leads</strong> confirm it: V7 (left posterior axillary line), V8 (tip of the left shoulder blade) and V9 (beside the spine), level with V6. ST elevation of <strong>0.5 mm</strong> there is enough.</li>
  </ul>
  <p>Posterior MI accompanies about 15 to 20% of STEMIs, usually with an inferior or lateral MI; isolated posterior MI makes up about 3 to 11%.</p>

  <h2 id="tips">Practical Tips</h2>
  <ul>
    <li>In any inferior MI, record V4R and posterior leads; we suggest making this routine.</li>
    <li>ST depression in V1 to V3 is not always &ldquo;just ischaemia&rdquo;; check V7 to V9.</li>
    <li>If the first ECG is normal and pain continues, we suggest repeating it as your unit&rsquo;s protocol directs.</li>
    <li>Location helps the cath lab team plan, but the angiogram finds the actual blockage. See {A('/blog-angiogram-vs-angioplasty.html', 'angiogram vs angioplasty')}.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Fast, accurate ECGs drive the door-to-balloon time. Pulse supplies 3, 6 and 12-channel ECG machines for casualty and ICU (see the {ECGM}), and cath lab devices such as {A('/cardiac-care/glider-ptca-balloon/', 'PTCA balloons')} and drug-eluting stents for the angioplasty that follows.</p>''',
    facts=[
        'Inferior MI shows ST elevation in II, III and aVF; the right coronary artery is the culprit in about 80%.',
        'Anterior MI shows ST elevation in the chest leads and usually means the LAD artery is blocked.',
        'Anterior MI had 11.9% in-hospital death vs 2.8% for inferior MI in the study cited by LITFL.',
        'Right ventricular involvement occurs in about 40% of inferior MIs; nitrates are used with caution.',
        'Posterior MI is confirmed by 0.5 mm ST elevation in V7 to V9 and accompanies 15 to 20% of STEMIs.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines, PTCA balloons and stents.',
    ],
    faqs=[
        ('Which leads show an inferior wall MI?', 'ST elevation in leads II, III and aVF, usually with reciprocal ST depression in aVL.'),
        ('Which artery causes an inferior wall MI?', 'The right coronary artery in about 80% of cases and the circumflex in about 18%. ST elevation in III greater than II points to the right coronary artery.'),
        ('What is LAD on an ECG?', 'LAD is the left anterior descending artery. A blocked LAD causes an anterior MI, with ST elevation in the chest leads V1 to V6.'),
        ('Which leads show an anterior MI?', 'V2 to V5 for anterior, V1 to V4 for anteroseptal, and V1 to V6 plus I and aVL for an extensive anterior MI.'),
        ('Which heart attack location is most dangerous?', 'Anterior MI has the poorest outlook. In the study cited by LITFL, in-hospital death was 11.9% vs 2.8% for inferior MI.'),
        ('How is a posterior MI seen on an ECG?', 'As horizontal ST depression with tall R waves and upright T waves in V1 to V3. Posterior leads V7 to V9 confirm it with 0.5 mm of ST elevation.'),
        ('Where are leads V7, V8 and V9 placed?', 'Level with V6: V7 on the left posterior axillary line, V8 at the tip of the left shoulder blade and V9 beside the spine.'),
        ('What is right ventricular infarction?', 'Damage to the right ventricle, which occurs in about 40% of inferior MIs. Lead V4R helps show it, and nitrates are used with caution.'),
        ('What is Wellens syndrome?', 'Deep or biphasic T waves in V2 and V3 that point to a critical narrowing of the proximal LAD and warn of a large anterior MI.'),
        ('What are de Winter T waves?', 'Upsloping ST depression with tall, peaked T waves in the chest leads. It is treated as a STEMI equivalent for a blocked LAD.'),
        ('Which leads show a lateral MI?', 'I and aVL for high lateral, and V5 and V6 for low lateral. With an inferior MI, lateral ST elevation points to the circumflex artery.'),
        ('Can a heart attack happen with a normal ECG?', 'It can be missed. A posterior MI does not show ST elevation on the standard 12 leads, so extra leads, repeat ECGs and blood tests help.'),
        ('Why do doctors record V4R in an inferior MI?', 'To look for right ventricular involvement, which changes treatment, especially the use of nitrates.'),
        ('Which ECG machine is used in casualty for heart attacks?', 'A 12-channel ECG machine that prints all leads at once. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies 3, 6 and 12-channel ECG machines.'),
    ],
    sources=[
        f'<a href="{L_INF}" {S}>Inferior STEMI</a> (LITFL ECG Library, accessed December 2026)',
        f'<a href="{L_ANT}" {S}>Anterior Myocardial Infarction</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_POST}" {S}>Posterior Myocardial Infarction</a> (LITFL ECG Library, accessed December 2026)',
        f'<a href="{UDMI}" {S}>Fourth Universal Definition of Myocardial Infarction</a> (ESC/ACC/AHA/WHF, Circulation, 2018)',
    ],
    disclaimer='This guide is general information for learning, not medical advice. A suspected heart attack is an emergency; ECGs must be interpreted by a qualified doctor.',
    related=[
        rel('blog-ecg-patterns-vt-svt-lbbb.html', 'ECG Patterns', 'ECG Patterns: VT, SVT, LBBB'),
        rel('blog-abnormal-ecg-report-meaning.html', 'Abnormal ECG Report', 'Abnormal ECG Report'),
        rel('blog-12-lead-ecg-electrode-placement.html', '12-Lead ECG Electrode Placement', 'ECG Lead Placement'),
        rel('blog-angiogram-vs-angioplasty.html', 'Angiogram vs Angioplasty', 'Angiogram vs Angioplasty'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines.',
)

GUIDES += [ARR, HYP, MIL]
