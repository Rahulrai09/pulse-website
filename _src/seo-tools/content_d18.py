L_PE = 'https://litfl.com/ecg-changes-in-pulmonary-embolism/'
L_ST = 'https://litfl.com/sinus-tachycardia-ecg-library/'
L_AX = 'https://litfl.com/ecg-axis-interpretation/'
L_HYPO = 'https://litfl.com/hypokalaemia-ecg-library/'
L_U = 'https://litfl.com/u-wave-ecg-library/'
L_HYPER = 'https://litfl.com/hyperkalaemia-ecg-library/'
L_RATE = 'https://litfl.com/ecg-rate-interpretation/'

ECGM = "{A('/critical-care/12-channel-ecg-machine/', 'Pulse 12-channel ECG machine')}"
ECG12 = A('/critical-care/12-channel-ecg-machine/', 'Pulse 12-channel ECG machine')
MON7 = A('/critical-care/7-para-patient-monitor/', '7-para patient monitor')
MON5 = A('/critical-care/5-para-patient-monitor/', '5-para patient monitor')
ECG3 = A('/critical-care/3-channel-ecg-machine/', '3-channel ECG machine')

DISC = 'This guide is general information for learning, not medical advice. ECGs must be interpreted by a qualified doctor alongside symptoms and tests.'

# ---------------------------------------------------------------- PULMONARY EMBOLISM ECG
PE = dict(file='blog-pulmonary-embolism-ecg.html', banner='Pulmonary Embolism ECG',
    date_iso='2026-12-14', date_txt='December 14, 2026',
    topic='Pulmonary Embolism ECG',
    title='Pulmonary Embolism ECG: S1Q3T3 and Other Signs | Pulse',
    desc='The ECG changes seen in pulmonary embolism, how often each appears, what S1Q3T3 and right heart strain mean, and why a normal ECG does not rule out PE.',
    h1='Pulmonary Embolism on ECG: S1Q3T3, Right Heart Strain and More',
    deck='A clot in the lung arteries strains the right side of the heart, and that strain can show on the ECG. Here are the signs, how often each one appears, and their limits.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('The most common ECG finding in <strong>pulmonary embolism (PE)</strong> is <strong>sinus tachycardia</strong> (44% of patients). Other signs are <strong>right heart strain</strong> (T wave inversion in V1 to V4, 34%), <strong>RBBB</strong> (18%), <strong>right axis deviation</strong> (16%) and the classic <strong>S1Q3T3</strong> pattern (20%). About 18% of patients with PE have a completely normal ECG, so the ECG cannot rule PE out. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and patient monitors.'),
    body=f'''  <h2 id="at-a-glance">PE on ECG at a Glance</h2>
  <p>The LITFL ECG Library (Burns and Buttner, updated October 2024) gives these frequencies for ECG findings in PE:</p>
  {table(['ECG finding', 'How often it is seen in PE'], [
        ['Nonspecific ST and T wave changes', '50%'],
        ['Sinus tachycardia', '44%'],
        ['Right ventricular strain (T inversion in V1 to V4)', '34%'],
        ['S1Q3T3 pattern', '20%'],
        ['Complete or incomplete RBBB', '18%'],
        ['Completely normal ECG', '18%'],
        ['Right axis deviation', '16%'],
        ['Right atrial enlargement (P pulmonale)', '9%'],
        ['Atrial arrhythmias (AF, flutter, atrial tachycardia)', '8%'],
  ])}
  <p>None of these signs proves PE on its own. The ECG is one clue, read together with symptoms, oxygen levels, blood tests and scans. New to ECGs? Start with {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')}.</p>

  <h2 id="why">Why PE Changes the ECG</h2>
  <p>A clot that blocks the lung arteries raises the pressure the right ventricle has to pump against. The right side of the heart stretches and strains. That strain changes how the electrical signal spreads, which is why most PE signs point to the right side: right axis, right bundle branch block, T wave changes over the right chest leads and a tall P wave from a stretched right atrium. The heart also speeds up to keep blood flowing, which is why a fast rate is the most common finding.</p>

  <h2 id="sinus-tachycardia">Sinus Tachycardia: the Most Common Sign</h2>
  <p>Sinus tachycardia means a normal rhythm from the sinus node at a rate over 100 a minute. LITFL reports it in 44% of PE patients, which makes it the most common ECG finding. It is also very common in fever, pain, anxiety, blood loss and many other illnesses, so on its own it says little. An unexplained fast rate in a breathless patient, though, is a reason to think about PE. See our guide to {A('/blog-sinus-tachycardia-ecg-axis.html', 'sinus tachycardia and ECG axis')}.</p>
<!--MID-->

  <h2 id="s1q3t3">What Is S1Q3T3?</h2>
  <p>S1Q3T3 is the best-known PE sign, sometimes called the McGinn-White sign. It has three parts:</p>
  <ul>
    <li><strong>S1:</strong> a deep S wave in lead I.</li>
    <li><strong>Q3:</strong> a Q wave in lead III.</li>
    <li><strong>T3:</strong> an inverted T wave in lead III.</li>
  </ul>
  <p>It reflects sudden strain on the right ventricle. LITFL reports it in 20% of PE patients and notes that it is <strong>neither sensitive nor specific</strong>: most patients with PE do not have it, and it can appear in other lung and heart conditions. Seeing S1Q3T3 should prompt a doctor to consider PE, not confirm it.</p>

  <h2 id="right-heart-strain">Right Heart Strain Pattern</h2>
  <p>Right ventricular strain shows as <strong>T wave inversion in V1 to V4</strong>, sometimes with T wave inversion in II, III and aVF as well. LITFL links it to high pressure in the lung arteries and reports it in 34% of PE patients.</p>
  <p>The combination matters. LITFL describes T wave inversion in the inferior leads and the right chest leads <strong>at the same time</strong> as the most specific ECG finding for PE. In a study by Kosuge and colleagues cited on that page, negative T waves in both lead III and V1 were seen in 88% of PE patients but only 1% of patients with acute coronary syndrome (a heart attack or unstable angina). This helps tell PE apart from an anterior heart attack, which can also invert T waves in the chest leads. Compare with our guide to {A('/blog-heart-attack-location-ecg-inferior-anterior.html', 'heart attack location on ECG')}.</p>

  <h2 id="other-signs">Other PE Signs on ECG</h2>
  <ul>
    <li><strong>Right bundle branch block</strong> (complete or incomplete), in 18%. See {A('/blog-lvh-rvh-rbbb-ecg-criteria.html', 'RBBB criteria')}.</li>
    <li><strong>Right axis deviation</strong>, in 16%. A very extreme right axis can look like a left axis on the machine report, which LITFL calls a pseudo left axis.</li>
    <li><strong>Dominant R wave in V1</strong>, from sudden stretching of the right ventricle.</li>
    <li><strong>P pulmonale</strong>: a peaked P wave over 2.5 mm in lead II, in 9%.</li>
    <li><strong>Clockwise rotation</strong>: the point where R becomes larger than S moves towards V6, with a persistent S wave in V6.</li>
    <li><strong>Atrial arrhythmias</strong> such as atrial fibrillation or flutter, in 8%. See {A('/blog-atrial-flutter-wpw-brugada-ecg.html', 'AF and flutter on ECG')}.</li>
  </ul>

  <h2 id="normal-ecg">Can PE Have a Normal ECG?</h2>
  <p>Yes. LITFL reports that about <strong>18% of PE patients have a completely normal ECG</strong>. A normal tracing does not rule out PE. Doctors decide on PE using the whole picture: symptoms such as sudden breathlessness or chest pain, risk factors, oxygen levels, blood tests and imaging of the lung arteries. The ECG helps by pointing to right heart strain and by ruling in other causes of chest pain, such as a heart attack.</p>

  <h2 id="massive-pe">What a Large PE Can Look Like</h2>
  <p>LITFL shows an example of a massive PE in both lungs where several signs appear together: RBBB, an extreme right axis of about +180&deg;, T wave inversion in V1 to V4 and lead III, an S1Q3T3 pattern and a persistent S wave in V6. When many right-sided signs stack up in a breathless patient with low blood pressure, it is treated as an emergency.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Check the rate first. A fast rate with no clear cause is the most common PE clue.</li>
    <li>Look at lead III and V1 together. T wave inversion in both points away from a heart attack and towards PE.</li>
    <li>Compare with an old ECG if one exists. New right-sided changes carry more weight than old ones.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Right-sided signs are spread across the limb leads and the chest leads, so a full 12-lead tracing recorded at one time is the most useful. Continuous heart rate and oxygen monitoring helps track a breathless patient. Pulse supplies ECG machines and patient monitors; see the {ECG12} and the {MON7}.</p>''',
    facts=[
        'Sinus tachycardia is the most common ECG finding in pulmonary embolism, seen in 44% of patients.',
        'S1Q3T3 is seen in about 20% of PE patients and is neither sensitive nor specific.',
        'Right ventricular strain (T inversion in V1 to V4) is seen in 34% of PE patients.',
        'About 18% of PE patients have a completely normal ECG.',
        'T wave inversion in both lead III and V1 was seen in 88% of PE patients versus 1% of acute coronary syndrome patients in one study.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.',
    ],
    faqs=[
        ('What is the most common ECG finding in pulmonary embolism?', 'Sinus tachycardia, a normal rhythm over 100 a minute. The LITFL ECG Library reports it in 44% of PE patients.'),
        ('What is S1Q3T3?', 'A deep S wave in lead I, a Q wave in lead III and an inverted T wave in lead III. It reflects sudden strain on the right ventricle.'),
        ('Is S1Q3T3 diagnostic of pulmonary embolism?', 'No. It is seen in about 20% of PE patients and is neither sensitive nor specific. It should prompt a doctor to consider PE, not confirm it.'),
        ('What does right heart strain look like on ECG?', 'T wave inversion in V1 to V4, sometimes with T wave inversion in II, III and aVF. It is seen in about 34% of PE patients.'),
        ('Can pulmonary embolism have a normal ECG?', 'Yes. About 18% of patients with PE have a completely normal ECG, so a normal ECG does not rule PE out.'),
        ('Does pulmonary embolism cause right bundle branch block?', 'It can. Complete or incomplete RBBB is seen in about 18% of PE patients.'),
        ('What axis is seen in pulmonary embolism?', 'Right axis deviation is seen in about 16% of PE patients. A very extreme right axis can look like a left axis on the report.'),
        ('How do you tell PE from a heart attack on ECG?', 'T wave inversion in both lead III and V1 favours PE. In one study it was seen in 88% of PE patients but only 1% of patients with acute coronary syndrome.'),
        ('What is P pulmonale in PE?', 'A peaked P wave over 2.5 mm in lead II, from a stretched right atrium. It is seen in about 9% of PE patients.'),
        ('Can PE cause atrial fibrillation?', 'Yes. Atrial arrhythmias such as atrial fibrillation, flutter or atrial tachycardia are seen in about 8% of PE patients.'),
        ('What is clockwise rotation on ECG?', 'The point where the R wave becomes larger than the S wave moves towards V6, with a persistent S wave in V6. It can be a sign of right heart strain.'),
        ('Why does PE cause a fast heart rate?', 'A clot in the lung arteries makes the right ventricle work harder and lowers blood flow, so the heart speeds up to compensate.'),
        ('Is an ECG enough to diagnose pulmonary embolism?', 'No. The ECG is one clue. Doctors combine symptoms, oxygen levels, blood tests and imaging of the lung arteries.'),
        ('Which equipment helps assess a patient with suspected PE?', 'A 12-lead ECG and continuous heart rate and oxygen monitoring. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.'),
    ],
    sources=[
        f'<a href="{L_PE}" {S}>ECG Changes in Pulmonary Embolism</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_ST}" {S}>Sinus Tachycardia</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_AX}" {S}>ECG Axis Interpretation</a> (LITFL, Cadogan and Buttner, updated 17 November 2024)',
    ],
    disclaimer='This guide is general information for learning, not medical advice. Suspected pulmonary embolism is an emergency; ECGs must be interpreted by a qualified doctor.',
    related=[
        rel('blog-heart-attack-location-ecg-inferior-anterior.html', 'Heart Attack Location on ECG', 'Heart Attack Location on ECG'),
        rel('blog-lvh-rvh-rbbb-ecg-criteria.html', 'LVH RVH RBBB ECG', 'LVH, RVH and RBBB on ECG'),
        rel('blog-abnormal-ecg-report-meaning.html', 'Abnormal ECG Report', 'Abnormal ECG Report'),
        rel('blog-ecg-normal-values-pr-qrs-qt.html', 'ECG Normal Values', 'ECG Normal Values'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines and patient monitors.',
)

# ---------------------------------------------------------------- HYPOKALEMIA + U WAVE
HK = dict(file='blog-hypokalemia-ecg-u-wave.html', banner='Hypokalemia ECG U Wave',
    date_iso='2026-12-14', date_txt='December 14, 2026',
    topic='Hypokalemia ECG and U Wave',
    title='Hypokalemia ECG Changes and the U Wave Explained | Pulse',
    desc='How low potassium changes the ECG (flat T waves, ST depression, U waves, long QU), what a U wave is, and how hypokalemia differs from hyperkalemia on ECG.',
    h1='Hypokalemia on ECG: T Wave Changes, U Waves and Long QU',
    deck='Low potassium changes the end of each heartbeat on the ECG. Here are the signs by severity, what a U wave is, and how it compares with high potassium.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('<strong>Hypokalemia</strong> (potassium under 3.5 mmol/L) first shows on the ECG as <strong>smaller, flatter T waves</strong>. As potassium falls further, the ECG shows <strong>ST depression</strong>, <strong>prominent U waves</strong> (best seen in V2 and V3), a tall P wave, a longer PR and an apparent long QT that is really a <strong>long QU</strong> interval. Severe hypokalemia can trigger VT, VF and torsades de pointes. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and patient monitors.'),
    body=f'''  <h2 id="at-a-glance">Hypokalemia on ECG at a Glance</h2>
  {table(['Stage', 'Potassium (mmol/L)', 'What the ECG may show'], [
        ['Mild', '3.0 to 3.4', 'Often no clear change'],
        ['Moderate', '2.5 to 2.9', 'Changes usually start; smaller, flatter T waves first'],
        ['Below about 2.7', '&lt; 2.7', 'ST depression, T flattening or inversion, prominent U waves, tall P, long PR, long QU'],
        ['Severe', '2.4 or less', 'Extra beats, atrial arrhythmias; risk of VT, VF and torsades'],
  ])}
  <p>The bands above are from the LITFL ECG Library (Burns and Buttner, updated October 2024), which defines hypokalemia as potassium under 3.5 mmol/L. New to ECGs? Start with {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')}.</p>

  <h2 id="why">Why Low Potassium Changes the ECG</h2>
  <p>Potassium controls how heart muscle cells reset after each beat. That reset is drawn on the ECG as the T wave. When potassium is low, the reset is slower and less even, so the T wave shrinks and flattens, the ST segment dips, and a small wave after the T wave, the U wave, grows larger. The result is a long, low, drawn-out end to each beat.</p>

  <h2 id="changes">ECG Changes in Hypokalemia</h2>
  <p>LITFL lists the changes in roughly the order they appear:</p>
  <ul>
    <li><strong>Earliest sign:</strong> smaller T wave height. ECG changes usually appear only once potassium is moderately low, at 2.5 to 2.9 mmol/L.</li>
    <li><strong>Taller, wider P waves</strong> and a <strong>longer PR interval</strong>.</li>
    <li><strong>ST depression</strong> across many leads, with <strong>T wave flattening or inversion</strong>.</li>
    <li><strong>Prominent U waves</strong>, best seen in V2 and V3.</li>
    <li>An <strong>apparent long QT</strong>. LITFL explains that this is often a <strong>long QU</strong> interval: the T wave has faded and merged with a large U wave, so the machine measures to the end of the U wave.</li>
  </ul>
  <p>As potassium keeps falling, the heart becomes irritable. LITFL lists frequent extra beats from the upper and lower chambers, atrial fibrillation, flutter and atrial tachycardia, and the life-threatening rhythms VT, VF and <strong>torsades de pointes</strong>. See {A('/blog-ecg-patterns-vt-svt-lbbb.html', 'VT and SVT on ECG')}.</p>
  <p>LITFL also notes that low potassium often comes with <strong>low magnesium</strong>, which adds to the risk of these rhythms.</p>
<!--MID-->

  <h2 id="u-wave">What Is a U Wave?</h2>
  <p>A U wave is a small bump that follows the T wave. According to the LITFL ECG Library (Burns, 2020):</p>
  <ul>
    <li>It is about <strong>0.5 mm</strong> tall and usually points the same way as the T wave.</li>
    <li>It is best seen in <strong>V2 and V3</strong>.</li>
    <li>A normal U wave is no more than 1 to 2 mm and under <strong>25% of the T wave height</strong>.</li>
    <li>It becomes easier to see when the heart rate is below about <strong>65 a minute</strong>, because it gets bigger as the rate slows.</li>
    <li>Its exact source is not known. One theory is late resetting of the Purkinje fibres, the heart&rsquo;s fast wiring.</li>
  </ul>
  <p>So a small U wave in a slow, healthy heart is normal. What matters is its size and its direction.</p>

  <h2 id="prominent-u">Causes of a Prominent U Wave</h2>
  <p>A U wave is called prominent when it is over 1 to 2 mm or more than 25% of the T wave. LITFL names <strong>slow heart rate</strong> and <strong>severe hypokalemia</strong> as the most common causes. Others include:</p>
  {table(['Group', 'Examples'], [
        ['Blood salts and temperature', 'Low calcium, low magnesium, low body temperature'],
        ['Heart and brain', 'Left ventricular hypertrophy, hypertrophic cardiomyopathy, raised pressure in the skull'],
        ['Medicines', 'Digoxin, some antipsychotics (thioridazine), some rhythm drugs (quinidine, procainamide, sotalol, amiodarone)'],
  ])}

  <h2 id="inverted-u">What Does an Inverted U Wave Mean?</h2>
  <p>An inverted U wave points the opposite way to an upright T wave. LITFL calls it highly specific for heart disease. Causes include coronary artery disease, high blood pressure, valve disease, heart muscle disease, congenital heart disease and an overactive thyroid. In a patient with chest pain, an inverted U wave is a very specific sign of reduced blood flow to the heart muscle, and it should be taken seriously.</p>

  <h2 id="hypo-vs-hyper">Hypokalemia vs Hyperkalemia on ECG</h2>
  <p>Low and high potassium pull the ECG in opposite directions, which LITFL calls a push-pull effect.</p>
  {table(['', 'Hypokalemia (low)', 'Hyperkalemia (high)'], [
        ['Defined as', 'Under 3.5 mmol/L', 'Over 5.2 mmol/L (LITFL)'],
        ['T wave', 'Small, flat or inverted', 'Tall and peaked'],
        ['Extra wave', 'Prominent U wave', 'No U wave pattern'],
        ['P wave', 'Taller', 'Flatter or lost'],
        ['QRS', 'Usually normal width', 'Widens as potassium rises'],
        ['Rhythm risk', 'Extra beats, VT, VF, torsades', 'Slow rhythms, heart block, sine wave, VF, asystole'],
  ])}
  <p>LITFL warns that the ECG does not always track the potassium level closely; with high potassium, a patient with a near-normal ECG can still have a cardiac arrest. A blood test is needed to confirm the level either way. For people on dialysis, potassium is a daily concern; see our {A('/blog-dialysis-diet-potassium-phosphorus-fluid.html', 'dialysis diet guide')}.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Look at V2 and V3 for a bump after the T wave before accepting a long QT on the report.</li>
    <li>A long QT with flat T waves and big U waves points to low potassium; check the blood level.</li>
    <li>An inverted U wave in a patient with chest pain needs urgent review.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>U waves are small, so a clean tracing with good chest lead contact and a steady baseline makes them easier to see. Patients with low or high potassium are often watched on a monitor for extra beats and dangerous rhythms. Pulse supplies ECG machines and patient monitors; see the {ECG12} and the {MON5}.</p>''',
    facts=[
        'Hypokalemia is potassium under 3.5 mmol/L; mild 3.0 to 3.4, moderate 2.5 to 2.9, severe 2.4 or less.',
        'The earliest ECG sign of hypokalemia is a smaller T wave; changes usually appear at 2.5 to 2.9 mmol/L.',
        'Hypokalemia causes ST depression, T flattening, prominent U waves and an apparent long QT that is really a long QU interval.',
        'A normal U wave is about 0.5 mm, best seen in V2 and V3, and under 25% of the T wave height.',
        'An inverted U wave is highly specific for heart disease.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.',
    ],
    faqs=[
        ('What are the ECG changes in hypokalemia?', 'Smaller, flatter T waves first, then ST depression, prominent U waves, taller P waves, a longer PR interval and an apparent long QT that is really a long QU.'),
        ('What is the first ECG sign of low potassium?', 'A drop in T wave height. ECG changes usually appear once potassium is moderately low, at 2.5 to 2.9 mmol/L.'),
        ('At what potassium level do ECG changes appear?', 'Usually at moderate hypokalemia, 2.5 to 2.9 mmol/L. Prominent U waves and ST depression are listed for levels below about 2.7 mmol/L.'),
        ('What is a U wave on an ECG?', 'A small bump of about 0.5 mm after the T wave, usually pointing the same way. It is best seen in V2 and V3 and easier to see at slow heart rates.'),
        ('Is a U wave normal?', 'A small U wave is normal, especially when the heart rate is below about 65 a minute. It is abnormal if it is over 1 to 2 mm or more than 25% of the T wave, or if it is inverted.'),
        ('What causes a prominent U wave?', 'Most often a slow heart rate or severe hypokalemia. Others include low calcium or magnesium, low body temperature, LVH and some drugs such as digoxin and sotalol.'),
        ('What does an inverted U wave mean?', 'It is highly specific for heart disease, such as coronary artery disease or high blood pressure. In chest pain it is a very specific sign of reduced blood flow to the heart.'),
        ('What is a long QU interval?', 'In hypokalemia the T wave fades and merges with a large U wave. The apparent long QT is really measured to the end of the U wave, so it is called a QU interval.'),
        ('Can low potassium cause dangerous heart rhythms?', 'Yes. Severe hypokalemia can cause frequent extra beats, atrial fibrillation, VT, VF and torsades de pointes.'),
        ('What is the difference between hypokalemia and hyperkalemia on ECG?', 'Low potassium flattens the T wave and adds U waves. High potassium makes tall peaked T waves, flattens the P wave and widens the QRS.'),
        ('What potassium level is hypokalemia?', 'Under 3.5 mmol/L. Mild is 3.0 to 3.4, moderate is 2.5 to 2.9 and severe is 2.4 or less.'),
        ('Does low magnesium matter with low potassium?', 'Yes. Low potassium often comes with low magnesium, and both raise the risk of abnormal heart rhythms.'),
        ('Can an ECG measure potassium?', 'No. It can suggest low or high potassium, but the ECG does not track the level closely. A blood test confirms it.'),
        ('Which equipment helps watch patients with potassium problems?', 'A 12-lead ECG and continuous monitoring for rhythm changes. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.'),
    ],
    sources=[
        f'<a href="{L_HYPO}" {S}>Hypokalaemia</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_U}" {S}>U Wave</a> (LITFL ECG Library, Burns, 1 August 2020)',
        f'<a href="{L_HYPER}" {S}>Hyperkalaemia</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
    ],
    disclaimer=DISC,
    related=[
        rel('blog-ecg-normal-values-pr-qrs-qt.html', 'ECG Normal Values', 'ECG Normal Values'),
        rel('blog-abnormal-ecg-report-meaning.html', 'Abnormal ECG Report', 'Abnormal ECG Report'),
        rel('blog-ecg-patterns-vt-svt-lbbb.html', 'ECG Patterns', 'ECG Patterns: VT, SVT, LBBB'),
        rel('blog-dialysis-diet-potassium-phosphorus-fluid.html', 'Dialysis Diet', 'Dialysis Diet: Potassium and Fluid'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines and patient monitors.',
)

# ---------------------------------------------------------------- SINUS TACHYCARDIA + AXIS
TA = dict(file='blog-sinus-tachycardia-ecg-axis.html', banner='Sinus Tachycardia ECG Axis',
    date_iso='2026-12-14', date_txt='December 14, 2026',
    topic='Sinus Tachycardia and ECG Axis',
    title='Sinus Tachycardia ECG, Heart Rate and Axis Guide | Pulse',
    desc='How to spot sinus tachycardia on an ECG, three ways to work out heart rate, and how to read the ECG axis with leads I and aVF, with causes of each.',
    h1='Sinus Tachycardia on ECG, Heart Rate and ECG Axis Explained',
    deck='Rate and axis are two of the first things to check on any ECG. Here is how to measure the rate, when a fast rate is sinus tachycardia, and how to read the axis in seconds.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('<strong>Sinus tachycardia</strong> is a normal sinus rhythm with a resting rate <strong>over 100 a minute</strong> in adults. To work out the rate, divide <strong>300</strong> by the number of large squares between two R waves, or count R waves on a 10-second strip and multiply by 6. The <strong>normal ECG axis</strong> is <strong>-30&deg; to +90&deg;</strong>: if leads I and aVF are both positive, the axis is normal. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and patient monitors.'),
    body=f'''  <h2 id="at-a-glance">At a Glance</h2>
  {table(['Check', 'Normal (adult)', 'Abnormal'], [
        ['Heart rate', '50 to 100 a minute (LITFL)', 'Over 100 = tachycardia; under 50 = bradycardia'],
        ['Axis', '-30&deg; to +90&deg;', 'Left under -30&deg;; right over +90&deg;; extreme -90&deg; to 180&deg;'],
  ])}
  <p>New to ECGs? Start with {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')} and {A('/blog-12-lead-ecg-electrode-placement.html', '12-lead electrode placement')}.</p>

  <h2 id="heart-rate">How to Calculate Heart Rate on an ECG</h2>
  <p>On standard ECG paper running at <strong>25 mm a second</strong>, a 10-second strip is 50 large squares long. The LITFL ECG Library (Cadogan and Buttner, updated November 2024) gives three methods:</p>
  {table(['Method', 'How', 'Best for'], [
        ['Large square (300 rule)', '300 &divide; number of large squares between two R waves', 'Regular rhythms'],
        ['Small square (1500 rule)', '1500 &divide; number of small squares between two R waves', 'Fast regular rhythms'],
        ['R wave count', 'Count R waves on a 10-second strip &times; 6', 'Slow or irregular rhythms'],
  ])}
  <p>For example, 3 large squares between R waves gives 300 &divide; 3 = 100 a minute. If the machine runs at a different paper speed, such as 50 mm a second, the formulas must be adjusted. In atrial fibrillation, where the gaps vary, use the R wave count; see {A('/blog-atrial-flutter-wpw-brugada-ecg.html', 'AF and flutter on ECG')}.</p>

  <h2 id="sinus-tachycardia">What Is Sinus Tachycardia?</h2>
  <p>Sinus tachycardia means the heart&rsquo;s natural pacemaker, the sinus node, is firing fast. According to the LITFL ECG Library (Burns and Buttner, updated October 2024), it is <strong>sinus rhythm with a resting rate over 100 a minute</strong> in adults. In children it means a rate above the normal range for their age:</p>
  {table(['Age', 'Normal heart rate (per minute)'], [
        ['Newborn', '110 to 150'],
        ['2 years', '85 to 125'],
        ['4 years', '75 to 115'],
        ['6 years and older', '60 to 100'],
  ])}
<!--MID-->

  <h2 id="ecg-signs">Sinus Tachycardia on ECG</h2>
  <ul>
    <li>A <strong>P wave before every QRS</strong>, with the same shape each time.</li>
    <li>P waves <strong>upright in lead II</strong>, as in normal sinus rhythm.</li>
    <li>A regular rhythm over 100 a minute in adults.</li>
    <li>At very fast rates, the P wave can sit on top of the T wave before it. LITFL describes this as a <strong>camel hump</strong> shape.</li>
  </ul>
  <p>When P waves are hidden like this, sinus tachycardia can look like other fast rhythms, such as SVT or atrial flutter at 150. Signs that favour sinus tachycardia are a rate that speeds up and slows down gradually and a clear cause. Compare with {A('/blog-ecg-patterns-vt-svt-lbbb.html', 'SVT and VT on ECG')}.</p>

  <h2 id="causes">Causes of Sinus Tachycardia</h2>
  <p>LITFL notes that sinus tachycardia is <strong>usually a response to something else</strong>. Treating the cause, not the rate, is the usual approach.</p>
  {table(['Group', 'Examples (LITFL)'], [
        ['Body stress', 'Exercise, pain, anxiety, fever, sepsis'],
        ['Low oxygen or blood volume', 'Blood or fluid loss, low oxygen, anaemia, high carbon dioxide, acid in the blood'],
        ['Heart and lungs', 'Pulmonary embolism, fluid around the heart (tamponade)'],
        ['Hormones and withdrawal', 'Overactive thyroid, alcohol withdrawal'],
        ['Drugs and stimulants', 'Asthma inhalers (beta-agonists), caffeine, theophylline, marijuana, some other medicines'],
  ])}
  <p>When a fast sinus rate continues with symptoms and all these causes have been ruled out, doctors may diagnose <strong>inappropriate sinus tachycardia</strong>, a separate condition. An unexplained fast rate in a breathless patient can be a sign of a lung clot; see {A('/blog-pulmonary-embolism-ecg.html', 'pulmonary embolism on ECG')}.</p>

  <h2 id="axis">What Is the ECG Axis?</h2>
  <p>The axis is the average direction of the heart&rsquo;s electrical signal as it spreads through the ventricles, measured in degrees. The LITFL ECG Library (Cadogan and Buttner, updated November 2024) gives these ranges:</p>
  {table(['Axis', 'Range'], [
        ['Normal', '-30&deg; to +90&deg;'],
        ['Left axis deviation (LAD)', 'Less than -30&deg;'],
        ['Right axis deviation (RAD)', 'More than +90&deg;'],
        ['Extreme axis (northwest axis)', '-90&deg; to 180&deg;'],
  ])}

  <h2 id="quadrant">How to Read the Axis: Leads I and aVF</h2>
  <p>The quickest way is to check whether the QRS is mainly positive (upward) or negative (downward) in two leads:</p>
  {table(['Lead I', 'Lead aVF', 'Axis'], [
        ['Positive', 'Positive', 'Normal'],
        ['Positive', 'Negative', 'Left axis deviation'],
        ['Negative', 'Positive', 'Right axis deviation'],
        ['Negative', 'Negative', 'Extreme axis'],
  ])}
  <p><strong>Add lead II</strong> to refine a left axis. LITFL explains that lead I positive with lead II equal up and down suggests a <strong>physiological</strong> (harmless) left axis, while lead I positive with leads II and aVF negative suggests a <strong>pathological</strong> left axis.</p>

  <h2 id="axis-causes">Causes of Axis Deviation</h2>
  {table(['Axis', 'Causes (LITFL)'], [
        ['Left axis deviation', 'LVH, LBBB, inferior heart attack, pacing, WPW, left anterior fascicular block, a horizontally placed heart'],
        ['Right axis deviation', 'RVH, sudden right heart strain such as PE, lateral heart attack, COPD, high potassium, WPW, normal in young children, a vertically placed heart'],
        ['Extreme axis', 'Rhythms from the ventricles (such as VT), high potassium, severe RVH'],
  ])}
  <p>An axis change on its own rarely gives a diagnosis. It is a clue that points to other checks. See {A('/blog-lvh-rvh-rbbb-ecg-criteria.html', 'LVH and RVH criteria')}.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Check the paper speed before using any rate formula.</li>
    <li>Use the R wave count for irregular rhythms; the 300 rule only works when the rhythm is regular.</li>
    <li>Before calling a fast rate sinus tachycardia, find the P wave in lead II; look on the T wave if it is hidden.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Most ECG machines print the rate and axis automatically, but the numbers are only as good as the tracing. A clean signal and correct limb lead placement keep the axis reading right. Pulse supplies 3, 6 and 12-channel ECG machines and patient monitors; see the {ECG12} and the {ECG3}.</p>''',
    facts=[
        'Sinus tachycardia is sinus rhythm with a resting rate over 100 a minute in adults.',
        'Heart rate on standard 25 mm/s ECG paper is 300 divided by the large squares between R waves, or R waves on a 10-second strip times 6.',
        'The normal ECG axis is -30 to +90 degrees; left axis deviation is less than -30, right axis deviation more than +90.',
        'If leads I and aVF are both positive, the axis is normal.',
        'Sinus tachycardia is usually secondary to a cause such as fever, pain, blood loss, low oxygen or pulmonary embolism.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies 3, 6 and 12-channel ECG machines.',
    ],
    faqs=[
        ('What is sinus tachycardia on an ECG?', 'A normal sinus rhythm, with a P wave before every QRS, at a resting rate over 100 a minute in adults.'),
        ('What heart rate is sinus tachycardia?', 'Over 100 a minute at rest in adults. In children it means a rate above the normal range for their age.'),
        ('How do you calculate heart rate from an ECG?', 'Divide 300 by the number of large squares between two R waves, or 1500 by the small squares. For irregular rhythms, count R waves on a 10-second strip and multiply by 6.'),
        ('What is the 300 rule on an ECG?', 'On standard 25 mm a second paper, the heart rate is 300 divided by the number of large squares between two R waves. It works for regular rhythms.'),
        ('What is a normal heart rate on ECG?', 'LITFL gives 50 to 100 a minute for adults. Over 100 is tachycardia and under 50 is bradycardia.'),
        ('What causes sinus tachycardia?', 'Usually another problem: exercise, pain, anxiety, fever, infection, blood loss, low oxygen, anaemia, pulmonary embolism, thyroid overactivity or stimulants such as caffeine.'),
        ('Is sinus tachycardia dangerous?', 'Sinus tachycardia itself is usually a response to something else. The cause, such as infection, blood loss or a lung clot, decides how serious it is.'),
        ('What is inappropriate sinus tachycardia?', 'A persistent fast sinus rate with symptoms after all the usual causes have been ruled out. It is a separate diagnosis.'),
        ('What is the normal ECG axis?', '-30 to +90 degrees. Left axis deviation is less than -30 degrees and right axis deviation is more than +90 degrees.'),
        ('How do you find the ECG axis quickly?', 'Look at leads I and aVF. Both positive is normal; I positive and aVF negative is left axis; I negative and aVF positive is right axis; both negative is extreme axis.'),
        ('What causes left axis deviation?', 'Common causes include LVH, LBBB, inferior heart attack, pacing, WPW and left anterior fascicular block.'),
        ('What causes right axis deviation?', 'Common causes include RVH, sudden right heart strain such as pulmonary embolism, COPD, lateral heart attack and high potassium. It is normal in young children.'),
        ('What is extreme axis deviation?', 'An axis between -90 and 180 degrees, also called northwest axis. Causes include ventricular rhythms such as VT, high potassium and severe RVH.'),
        ('Do ECG machines calculate rate and axis automatically?', 'Most do. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies 3, 6 and 12-channel ECG machines; a doctor should still confirm the reading.'),
    ],
    sources=[
        f'<a href="{L_ST}" {S}>Sinus Tachycardia</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_RATE}" {S}>ECG Rate Interpretation</a> (LITFL, Cadogan and Buttner, updated 17 November 2024)',
        f'<a href="{L_AX}" {S}>ECG Axis Interpretation</a> (LITFL, Cadogan and Buttner, updated 17 November 2024)',
    ],
    disclaimer=DISC,
    related=[
        rel('blog-ecg-normal-values-pr-qrs-qt.html', 'ECG Normal Values', 'ECG Normal Values'),
        rel('blog-12-lead-ecg-electrode-placement.html', '12-Lead ECG Electrode Placement', 'ECG Lead Placement'),
        rel('blog-ecg-patterns-vt-svt-lbbb.html', 'ECG Patterns', 'ECG Patterns: VT, SVT, LBBB'),
        rel('blog-patient-monitor-normal-values.html', 'Patient Monitor Normal Values', 'Patient Monitor Normal Values'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines and patient monitors.',
)

GUIDES += [PE, HK, TA]
