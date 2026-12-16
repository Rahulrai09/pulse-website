L_ST = 'https://litfl.com/st-segment-ecg-library/'
L_ISCH = 'https://litfl.com/myocardial-ischaemia-ecg-library/'
L_DEW = 'https://litfl.com/de-winter-t-wave/'
L_Q = 'https://litfl.com/q-wave-ecg-library/'
L_HCM = 'https://litfl.com/hypertrophic-cardiomyopathy-hcm-ecg-library/'
L_LEAD = 'https://litfl.com/ecg-limb-lead-reversal-ecg-library/'
L_RATE = 'https://litfl.com/ecg-rate-interpretation/'
EMP = 'https://empendium.com/mcmtextbook/chapter/B31.1269.3.6.1'
OEP = 'https://open-exam-prep.com/study-guides/cci-cct/cct-chapter-2/cct-2-3-ecg-calibration-paper-speed'

ECG12 = A('/critical-care/12-channel-ecg-machine/', 'Pulse 12-channel ECG machine')
ECG6 = A('/critical-care/6-channel-ecg-machine/', '6-channel ECG machine')
ECG3 = A('/critical-care/3-channel-ecg-machine/', '3-channel ECG machine')
MON7 = A('/critical-care/7-para-patient-monitor/', '7-para patient monitor')
DISC = 'This guide is general information for learning, not medical advice. ECGs must be interpreted by a qualified doctor alongside symptoms and tests.'

# ---------------------------------------------------------------- ST DEPRESSION
SD = dict(file='blog-st-depression-ecg-nstemi.html', banner='ST Depression ECG',
    date_iso='2026-12-16', date_txt='December 16, 2026',
    topic='ST Depression and NSTEMI on ECG',
    title='ST Depression on ECG: Causes, NSTEMI and Ischaemia | Pulse',
    desc='What ST depression on an ECG means, how much is significant, its causes (ischaemia, NSTEMI, reciprocal change, digoxin) and the danger patterns to know.',
    h1='ST Depression on ECG: Ischaemia, NSTEMI and Other Causes',
    deck='ST depression is one of the main ECG signs of a heart short of blood. Here is how it is measured, what it can mean, and which patterns need urgent action.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('<strong>ST depression</strong> is an ST segment that sits below the baseline, measured at the J point where the QRS ends. '
             '<strong>Horizontal or downsloping depression of 0.5 mm or more in two neighbouring leads</strong> suggests myocardial ischaemia; 1 mm or more is more specific. '
             'It is a key sign of <strong>NSTEMI</strong> and unstable angina, but can also come from reciprocal change, digoxin, low potassium, fast heart rates, bundle branch block or hypertrophy. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and patient monitors.'),
    body=f'''  <h2 id="at-a-glance">ST Depression at a Glance</h2>
  {table(['Finding', 'What it can mean'], [
        ['Horizontal or downsloping, 0.5 mm or more in 2 neighbouring leads', 'Myocardial ischaemia'],
        ['1 mm or more', 'More specific for ischaemia, worse outlook'],
        ['2 mm or more in 3 or more leads', 'High chance of NSTEMI'],
        ['Upsloping', 'Usually non-specific'],
        ['Widespread, with ST elevation in aVR', 'Left main or severe three-vessel disease'],
        ['V1-3 with tall R waves', 'Posterior heart attack'],
        ['Upsloping with tall T waves in chest leads', 'De Winter pattern: blocked LAD artery'],
  ])}
  <p>All figures come from the LITFL ECG Library (Burns, Cadogan and Buttner; pages updated 2023 to 2026). For normal ST values, see {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')}.</p>

  <h2 id="what-is">What Is ST Depression?</h2>
  <p>The ST segment is the flat line between the end of the QRS and the start of the T wave. Normally it sits level with the baseline. In ST depression it sits below it. LITFL measures it at the <strong>J point</strong>, where the QRS ends, and describes three shapes: upsloping, horizontal and downsloping.</p>

  <h2 id="significant">How Much ST Depression Is Significant?</h2>
  <p>Using the 2007 Task Force criteria quoted by LITFL:</p>
  <ul>
    <li><strong>0.5 mm or more</strong>, horizontal or downsloping, in at least two neighbouring leads suggests ischaemia.</li>
    <li><strong>1 mm or more</strong> is more specific and carries a worse outlook.</li>
    <li><strong>2 mm or more in three or more leads</strong> is linked to a high chance of NSTEMI and, LITFL notes, about 35% death within 30 days.</li>
    <li><strong>Upsloping</strong> ST depression, depression under 0.5 mm, and T wave flattening are non-specific on their own.</li>
  </ul>
  <p>Changes that appear or shift over time, compared with an earlier ECG, are strongly suggestive of ischaemia.</p>
<!--MID-->

  <h2 id="nstemi">ST Depression in NSTEMI and Unstable Angina</h2>
  <p>NSTEMI and unstable angina together are called non-ST elevation acute coronary syndrome. LITFL lists the two main ECG patterns as <strong>ST depression</strong> and <strong>T wave flattening or inversion</strong>. The ECG cannot tell the two apart: the difference is made later with a troponin blood test, and both are managed the same way at first.</p>
  <p>This &ldquo;subendocardial&rdquo; ischaemia often shows as widespread depression, most marked in leads I, II and V4 to V6. For T wave changes, see {A('/blog-t-wave-ecg-inverted-tall-abnormal.html', 'T wave on ECG')}.</p>

  <h2 id="causes">Other Causes of ST Depression</h2>
  {table(['Cause', 'What to look for (LITFL)'], [
        ['Reciprocal change', 'Mirror image of ST elevation elsewhere: inferior STEMI gives depression in aVL; lateral STEMI in III and aVF'],
        ['Posterior heart attack', 'Horizontal depression in V1-3 with tall R waves and upright T waves; ST elevation in V7-9'],
        ['Digoxin', 'Downsloping, &ldquo;sagging&rdquo; depression'],
        ['Low potassium', 'With flat T waves and U waves'],
        ['Fast heart rate (SVT)', 'Widespread horizontal depression, often in V4-6, that settles when the rate slows'],
        ['Bundle branch block, LVH, RVH, ventricular pacing', 'ST changes that come with the abnormal QRS'],
  ])}
  <p>LITFL notes that depression limited to the inferior or high lateral leads is more likely reciprocal change than subendocardial ischaemia, and the matching ST elevation may be subtle. See {A('/blog-heart-attack-location-ecg-inferior-anterior.html', 'heart attack location on ECG')}, {A('/blog-hypokalemia-ecg-u-wave.html', 'hypokalemia on ECG')} and {A('/blog-lvh-rvh-rbbb-ecg-criteria.html', 'LVH, RVH and RBBB')}.</p>

  <h2 id="danger">Danger Patterns Not to Miss</h2>
  <ul>
    <li><strong>Widespread ST depression with ST elevation in aVR</strong> (over 1 mm): seen with blockage of the left main coronary artery or severe three-vessel disease.</li>
    <li><strong>De Winter T waves:</strong> upsloping ST depression of more than 1 mm with tall, symmetrical T waves in the chest leads and no ST elevation. LITFL says this is seen in about 2% of acute LAD blockages and many guidelines treat it like a STEMI, needing immediate treatment to open the artery.</li>
    <li><strong>Posterior heart attack:</strong> ST depression in V1 to V3 can be the only clue; recording leads V7 to V9 shows the elevation.</li>
  </ul>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Measure at the J point and note the shape: horizontal and downsloping matter most.</li>
    <li>Check whether the changes are in neighbouring leads, and look for ST elevation elsewhere.</li>
    <li>Always compare with an old ECG, and repeat the ECG if pain continues.</li>
    <li>Check the medicine list (digoxin) and potassium.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Chest pain patients need a 12-lead ECG soon after arrival, repeat ECGs and continuous monitoring while troponin results come back. Pulse supplies ECG machines and patient monitors; see the {ECG12} and the {MON7}.</p>''',
    facts=[
        'ST depression is measured at the J point; horizontal or downsloping depression of 0.5 mm or more in two neighbouring leads suggests ischaemia.',
        'ST depression of 2 mm or more in three or more leads is linked to a high chance of NSTEMI.',
        'NSTEMI and unstable angina look the same on the ECG; troponin tells them apart.',
        'Widespread ST depression with ST elevation in aVR suggests left main or severe three-vessel disease.',
        'De Winter T waves are seen in about 2% of acute LAD blockages and are treated like a STEMI.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.',
    ],
    faqs=[
        ('What is ST depression on an ECG?', 'An ST segment that sits below the baseline, measured at the J point where the QRS ends. It is a key sign of myocardial ischaemia.'),
        ('How much ST depression is significant?', 'Horizontal or downsloping depression of 0.5 mm or more in two neighbouring leads suggests ischaemia; 1 mm or more is more specific.'),
        ('Does ST depression mean a heart attack?', 'Not always. It can mean NSTEMI or unstable angina, but also reciprocal change, digoxin, low potassium, a fast heart rate, bundle branch block or hypertrophy.'),
        ('What is NSTEMI on ECG?', 'A heart attack without ST elevation. The ECG may show ST depression or T wave flattening or inversion, and a troponin blood test confirms it.'),
        ('What is the difference between NSTEMI and unstable angina?', 'They look the same on the ECG. NSTEMI raises troponin; unstable angina does not.'),
        ('Is upsloping ST depression normal?', 'Upsloping ST depression is usually non-specific, except in the de Winter pattern with tall T waves in the chest leads.'),
        ('What causes ST depression besides ischaemia?', 'Reciprocal change, posterior heart attack, digoxin, low potassium, fast heart rates, bundle branch block, LVH, RVH and ventricular pacing.'),
        ('What is reciprocal ST depression?', 'A mirror image of ST elevation in another area. For example, an inferior STEMI causes ST depression in aVL.'),
        ('What does ST depression in V1 to V3 mean?', 'It can be a posterior heart attack, especially with tall R waves and upright T waves. Leads V7 to V9 can show the ST elevation.'),
        ('What does ST elevation in aVR with widespread ST depression mean?', 'It suggests blockage of the left main coronary artery or severe three-vessel disease.'),
        ('What are de Winter T waves?', 'Upsloping ST depression with tall, symmetrical T waves in the chest leads. It points to a blocked LAD artery and is treated like a STEMI.'),
        ('Can digoxin cause ST depression?', 'Yes. Digoxin causes a downsloping, sagging ST depression.'),
        ('Can a fast heart rate cause ST depression?', 'Yes. SVT can cause widespread ST depression that settles when the rate slows, so it does not always mean ischaemia.'),
        ('Which equipment helps detect ST depression?', 'A 12-lead ECG with repeat tracings and continuous monitoring. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.'),
    ],
    sources=[
        f'<a href="{L_ST}" {S}>ST Segment</a> (LITFL ECG Library, Burns and Buttner, updated 24 September 2026)',
        f'<a href="{L_ISCH}" {S}>Myocardial Ischaemia</a> (LITFL ECG Library, Burns and Cadogan, updated 8 October 2024)',
        f'<a href="{L_DEW}" {S}>De Winter T waves</a> (LITFL ECG Library, Cadogan and Buttner, updated 22 June 2023)',
    ],
    disclaimer=DISC,
    related=[
        rel('blog-heart-attack-location-ecg-inferior-anterior.html', 'Heart Attack Location on ECG', 'Heart Attack Location on ECG'),
        rel('blog-t-wave-ecg-inverted-tall-abnormal.html', 'T Wave ECG', 'T Wave on ECG'),
        rel('blog-ecg-normal-values-pr-qrs-qt.html', 'ECG Normal Values', 'ECG Normal Values'),
        rel('blog-hypokalemia-ecg-u-wave.html', 'Hypokalemia ECG U Wave', 'Hypokalemia and the U Wave'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines and patient monitors.',
)

# ---------------------------------------------------------------- Q WAVE
QW = dict(file='blog-q-wave-ecg-pathological.html', banner='Q Wave ECG',
    date_iso='2026-12-16', date_txt='December 16, 2026',
    topic='Q Wave on ECG',
    title='Q Wave on ECG: Normal vs Pathological Q Waves | Pulse',
    desc='What a Q wave is on an ECG, where small Q waves are normal, the criteria for pathological Q waves, and causes such as old heart attack and HCM.',
    h1='Q Wave on ECG: Normal vs Pathological Q Waves',
    deck='Small Q waves are normal in many leads. Big ones can mean an old heart attack. Here is how to tell them apart, and what else can cause them.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('A <strong>Q wave</strong> is a downward dip before the R wave on an ECG. Small Q waves are normal in leads I, aVL, V5 and V6. '
             'A Q wave is <strong>pathological</strong> if it is <strong>wider than 40 ms (1 small square)</strong>, <strong>deeper than 2 mm</strong>, more than 25% of the QRS height, or seen in V1 to V3. '
             'Pathological Q waves usually mean a current or past heart attack, but can also come from cardiomyopathy or wrong lead placement. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and patient monitors.'),
    body=f'''  <h2 id="at-a-glance">Q Waves at a Glance</h2>
  {table(['Q wave', 'Usually means'], [
        ['Small, narrow Q in I, aVL, V5, V6', 'Normal septal Q wave'],
        ['Deeper Q (over 2 mm) in III or aVR alone', 'Can be a normal variant'],
        ['Wider than 40 ms, deeper than 2 mm, over 25% of QRS, or in V1-3', 'Pathological: current or past heart attack'],
        ['Deep, narrow &ldquo;dagger&rdquo; Q in lateral leads', 'Hypertrophic cardiomyopathy (HCM)'],
        ['No septal Q in V5-6', 'Abnormal; most often left bundle branch block'],
  ])}
  <p>The criteria in this guide come from the LITFL ECG Library (Burns and Buttner, pages updated 2024 to 2026). See also {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')}.</p>

  <h2 id="what-is">What Is a Q Wave?</h2>
  <p>The QRS complex has up to three parts. A Q wave is any <strong>downward dip that comes before the R wave</strong>. LITFL explains that it reflects the normal spread of the electrical signal across the wall between the two ventricles (the septum), from left to right.</p>

  <h2 id="normal">Normal Q Waves</h2>
  <ul>
    <li>Small <strong>septal Q waves</strong> are usually seen in the left-facing leads I, aVL, V5 and V6.</li>
    <li>Small Q waves are normal in most leads.</li>
    <li>Deeper Q waves, over 2 mm, can be a <strong>normal variant in leads III and aVR</strong>.</li>
    <li>Q waves are <strong>not normally seen in V1 to V3</strong>.</li>
  </ul>
  <p>LITFL adds that missing septal Q waves in V5 and V6 should be treated as abnormal, most often because of left bundle branch block; see {A('/blog-ecg-patterns-vt-svt-lbbb.html', 'LBBB on ECG')}.</p>
<!--MID-->

  <h2 id="pathological">Pathological Q Wave Criteria</h2>
  <p>LITFL calls a Q wave pathological if it is any of:</p>
  {table(['Criterion', 'Value'], [
        ['Width', 'More than 40 ms (1 small square)'],
        ['Depth', 'More than 2 mm'],
        ['Size compared with the QRS', 'More than 25% of the QRS height'],
        ['Leads', 'Any Q wave in V1 to V3'],
  ])}
  <p>Pathological Q waves usually mean a <strong>current or past heart attack</strong>. The leads that show them point to the area of the heart involved: II, III and aVF for inferior, V1 to V4 for anterior, and I, aVL, V5 and V6 for lateral. See {A('/blog-heart-attack-location-ecg-inferior-anterior.html', 'heart attack location on ECG')}.</p>

  <h2 id="causes">Causes of Pathological Q Waves</h2>
  <ul>
    <li><strong>Heart attack</strong>, current or old.</li>
    <li><strong>Cardiomyopathies</strong>, such as hypertrophic cardiomyopathy and infiltrative heart muscle disease.</li>
    <li><strong>Extreme rotation</strong> of the heart in the chest.</li>
    <li><strong>Lead placement errors</strong>, such as arm leads placed on the legs.</li>
  </ul>

  <h2 id="hcm">Q Waves in Hypertrophic Cardiomyopathy</h2>
  <p>HCM is a thickened heart muscle condition. LITFL describes <strong>deep, narrow, &ldquo;dagger-like&rdquo; Q waves</strong> in the lateral leads (I, aVL, V5 and V6), sometimes also in II, III and aVF, together with LVH voltage. The key difference from a heart attack is width: HCM Q waves are <strong>under 40 ms</strong>, while heart attack Q waves are usually over 40 ms. LITFL calls HCM the leading cause of sudden cardiac death in young people, and shows a case where these Q waves were misread as an old heart attack. See {A('/blog-lvh-rvh-rbbb-ecg-criteria.html', 'LVH on ECG')}.</p>

  <h2 id="lead-errors">Wrong Lead Placement</h2>
  <p>LITFL warns that misplaced limb electrodes can mimic disease, including heart attack. Common clues: a fully inverted lead I with an upright aVR (left and right arm swapped), or a flat-line lead (an arm lead swapped with the right leg). If an ECG shows new Q waves that do not fit the patient, we suggest repeating it with the leads checked. See {A('/blog-12-lead-ecg-electrode-placement.html', '12-lead ECG electrode placement')}.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Measure width and depth, and compare the Q with the height of the QRS.</li>
    <li>Ignore a lone Q wave in III or aVR unless other leads agree.</li>
    <li>Check neighbouring leads: a heart attack shows Q waves in a group of leads facing one area.</li>
    <li>Compare with an old ECG to see whether the Q waves are new.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Correct electrode placement and a clean 12-lead tracing make Q waves easier to judge. Pulse supplies ECG machines; see the {ECG12} and the {ECG6}.</p>''',
    facts=[
        'A Q wave is a downward dip before the R wave; small septal Q waves are normal in I, aVL, V5 and V6.',
        'A Q wave is pathological if wider than 40 ms, deeper than 2 mm, over 25% of the QRS height, or seen in V1 to V3.',
        'Pathological Q waves usually mean a current or past heart attack.',
        'HCM causes deep, narrow dagger-like Q waves under 40 ms wide in the lateral leads.',
        'Wrong limb lead placement can mimic heart disease on an ECG.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.',
    ],
    faqs=[
        ('What is a Q wave on an ECG?', 'A downward dip before the R wave. It reflects the signal spreading across the septum from left to right.'),
        ('Are Q waves normal?', 'Small Q waves are normal in most leads, especially I, aVL, V5 and V6. Q waves are not normally seen in V1 to V3.'),
        ('What is a pathological Q wave?', 'A Q wave wider than 40 ms, deeper than 2 mm, more than 25% of the QRS height, or any Q wave in V1 to V3.'),
        ('What does a pathological Q wave mean?', 'Usually a current or past heart attack. Cardiomyopathy, extreme heart rotation and wrong lead placement can also cause them.'),
        ('Can a Q wave in lead III be normal?', 'Yes. A deeper Q wave in lead III or aVR alone can be a normal variant.'),
        ('What is a septal Q wave?', 'A small, narrow Q wave in the left-facing leads I, aVL, V5 and V6, caused by normal septal activation.'),
        ('What does a missing septal Q wave mean?', 'Absent septal Q waves in V5 and V6 are abnormal, most often because of left bundle branch block.'),
        ('Do Q waves mean an old heart attack?', 'Pathological Q waves often remain after a heart attack, so they can show an old one. Comparing with an earlier ECG helps date it.'),
        ('Which leads show Q waves in an inferior heart attack?', 'Leads II, III and aVF.'),
        ('What are dagger Q waves?', 'Deep, narrow Q waves in the lateral leads seen in hypertrophic cardiomyopathy. They are under 40 ms wide, unlike heart attack Q waves.'),
        ('How do I tell HCM Q waves from heart attack Q waves?', 'By width: HCM Q waves are under 40 ms, while heart attack Q waves are usually over 40 ms. HCM also shows LVH voltage.'),
        ('Can wrong electrode placement cause Q waves?', 'Misplaced limb electrodes can mimic disease, including a heart attack. If new Q waves do not fit the patient, we suggest repeating the ECG with leads checked.'),
        ('Is a small Q wave in V1 normal?', 'No. Q waves are not normally seen in V1 to V3, so any Q wave there is considered pathological.'),
        ('Which equipment helps check Q waves?', 'A 12-lead ECG with correct electrode placement. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.'),
    ],
    sources=[
        f'<a href="{L_Q}" {S}>Q Wave</a> (LITFL ECG Library, Burns and Buttner, updated 24 September 2026)',
        f'<a href="{L_HCM}" {S}>Hypertrophic Cardiomyopathy (HCM)</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
        f'<a href="{L_LEAD}" {S}>ECG Limb Lead Reversal</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
    ],
    disclaimer=DISC,
    related=[
        rel('blog-heart-attack-location-ecg-inferior-anterior.html', 'Heart Attack Location on ECG', 'Heart Attack Location on ECG'),
        rel('blog-12-lead-ecg-electrode-placement.html', '12-Lead ECG Electrode Placement', '12-Lead ECG Electrode Placement'),
        rel('blog-lvh-rvh-rbbb-ecg-criteria.html', 'LVH RVH RBBB ECG', 'LVH, RVH and RBBB on ECG'),
        rel('blog-st-depression-ecg-nstemi.html', 'ST Depression ECG', 'ST Depression on ECG'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines and patient monitors.',
)

# ---------------------------------------------------------------- ECG PAPER
EP = dict(file='blog-ecg-paper-grid-speed-calibration.html', banner='ECG Paper',
    date_iso='2026-12-16', date_txt='December 16, 2026',
    topic='ECG Paper',
    title='ECG Paper: Grid, Paper Speed and Calibration | Pulse',
    desc='How to read ECG paper: small and large squares, 25 and 50 mm/s paper speed, 10 mm/mV calibration, gain settings, and how to work out heart rate.',
    h1='ECG Paper Explained: Grid, Paper Speed and Calibration',
    deck='Every ECG measurement depends on the paper grid, the paper speed and the calibration. Here is what each square means and how to check your machine is set right.',
    cat='Critical Care', cat_url='/critical-care.html',
    mid='Choosing an ECG machine?',
    snippet=('ECG paper has a grid of <strong>1 mm small squares</strong> inside <strong>5 mm large squares</strong>. '
             'At the standard <strong>paper speed of 25 mm/s</strong>, one small square is <strong>0.04 seconds</strong> and one large square is <strong>0.2 seconds</strong>; 5 large squares make 1 second. '
             'At the standard <strong>calibration of 10 mm/mV</strong>, one small square up is 0.1 mV. '
             'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies 3, 6 and 12-channel ECG machines.'),
    body=f'''  <h2 id="at-a-glance">ECG Paper at a Glance</h2>
  {table(['Item', 'At 25 mm/s and 10 mm/mV'], [
        ['Small square', '1 mm = 0.04 s (40 ms) across, 0.1 mV up'],
        ['Large square', '5 mm = 0.2 s (200 ms) across, 0.5 mV up'],
        ['1 second', '5 large squares (25 small squares)'],
        ['10-second strip', '50 large squares (250 small squares)'],
        ['1 minute', '300 large squares (1,500 small squares)'],
        ['Calibration mark', '10 mm tall = 1 mV'],
  ])}
  <p>The figures come from the LITFL ECG Library, the McMaster Textbook of Internal Medicine and a cardiac technician study guide (updated 2022 to 2026). For normal wave sizes, see {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')}.</p>

  <h2 id="grid">The ECG Paper Grid</h2>
  <p>ECG paper is printed with fine lines 1 mm apart and thicker lines every 5 mm, making <strong>small squares</strong> (1 mm) and <strong>large squares</strong> (5 mm). The horizontal axis measures <strong>time</strong>; the vertical axis measures <strong>voltage</strong>. Every interval on the ECG, such as the PR, QRS and QT, is read by counting squares.</p>

  <h2 id="speed">Paper Speed: 25 mm/s and 50 mm/s</h2>
  {table(['Paper speed', 'Small square', 'Large square'], [
        ['25 mm/s (standard)', '0.04 s', '0.2 s'],
        ['50 mm/s', '0.02 s', '0.1 s'],
  ])}
  <p>25 mm/s is the standard speed. 50 mm/s stretches the trace, which a technician study guide says helps in very fast heart rates (over about 150 a minute) to show hidden P waves or flutter waves. LITFL warns that at any other speed, the usual heart rate shortcuts must be adjusted.</p>
<!--MID-->

  <h2 id="calibration">Calibration and Gain (mm/mV)</h2>
  <p>Each ECG starts or ends with a <strong>calibration mark</strong>, a square pulse. At standard gain it is <strong>10 mm tall for 1 mV</strong>, so one small square up equals 0.1 mV. Other settings:</p>
  {table(['Gain', 'Calibration mark', 'When it is used'], [
        ['10 mm/mV (standard)', '10 mm tall', 'Routine ECGs'],
        ['5 mm/mV (half)', '5 mm tall', 'Very tall QRS complexes that overlap, e.g. severe LVH'],
        ['20 mm/mV (double)', '20 mm tall', 'Very small complexes, e.g. obesity, emphysema, fluid around the heart'],
  ])}
  <p>If the calibration mark is not 10 mm, the McMaster textbook gives a simple correction: corrected height = measured height &times; 10 &divide; calibration mark height. A half-gain ECG read as standard can hide LVH; a double-gain ECG can make it look present. See {A('/blog-lvh-rvh-rbbb-ecg-criteria.html', 'LVH on ECG')}.</p>

  <h2 id="heart-rate">Working Out Heart Rate from ECG Paper</h2>
  <ul>
    <li><strong>Large square method</strong> (regular rhythm): 300 &divide; number of large squares between two R waves. One square = 300, two = 150, three = 100, four = 75, five = 60, six = 50.</li>
    <li><strong>Small square method</strong> (regular rhythm): 1,500 &divide; number of small squares between two R waves.</li>
    <li><strong>Irregular rhythm</strong>: count the QRS complexes in 6 seconds (30 large squares) and multiply by 10, or in a 10-second strip and multiply by 6.</li>
  </ul>
  <p>For more on heart rate, see {A('/blog-sinus-tachycardia-ecg-axis.html', 'sinus tachycardia and heart rate from ECG')}.</p>

  <h2 id="layouts">ECG Print Layouts and Channels</h2>
  <p>A 12-lead ECG records all 12 leads; the number of channels decides how many leads the machine prints side by side. A {ECG3} prints three leads at a time, a {ECG6} six, and a 12-channel machine all twelve. Common printouts include 3&times;4 with a lead II rhythm strip, and 6&times;2. We suggest checking which paper width and type (roll or folded pack) your machine takes before ordering paper, since paper is a running cost.</p>

  <h2 id="errors">Common Mistakes</h2>
  <ul>
    <li>Reading a 50 mm/s ECG as 25 mm/s: intervals look twice as long and the rate looks half.</li>
    <li>Ignoring a half or double gain setting: wave heights are wrongly judged.</li>
    <li>Using the 300 rule on an irregular rhythm.</li>
    <li>Using paper made for another machine, which may not print or feed correctly; we suggest buying the paper your machine&rsquo;s maker specifies.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Before each shift, we suggest checking that the machine prints the calibration mark at 10 mm and the speed at 25 mm/s. Pulse supplies 3, 6 and 12-channel ECG machines; see the {ECG12} and our {A('/blog-ecg-test-price-india.html', 'ECG test price guide')}.</p>''',
    facts=[
        'ECG paper has 1 mm small squares and 5 mm large squares.',
        'At 25 mm/s, a small square is 0.04 s, a large square is 0.2 s and 5 large squares make 1 second.',
        'At 50 mm/s, a small square is 0.02 s and a large square is 0.1 s.',
        'Standard calibration is 10 mm/mV; half (5 mm/mV) and double (20 mm/mV) gain are also used.',
        'Heart rate for a regular rhythm is 300 divided by the large squares between R waves.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies 3, 6 and 12-channel ECG machines.',
    ],
    faqs=[
        ('What does one small square on ECG paper mean?', 'At 25 mm/s and standard gain, one small square is 1 mm: 0.04 seconds across and 0.1 mV up.'),
        ('What does one large square on ECG paper mean?', 'At 25 mm/s, one large square is 5 mm, or 0.2 seconds. Up, it is 0.5 mV at standard gain.'),
        ('What is the standard ECG paper speed?', '25 mm per second. 50 mm per second is also used, for example to spread out very fast rhythms.'),
        ('How many seconds is a standard ECG strip?', 'A standard rhythm strip is 10 seconds: 50 large squares at 25 mm/s.'),
        ('What is ECG calibration?', 'A square mark printed on the ECG. At standard gain it is 10 mm tall for 1 mV, so wave heights can be measured.'),
        ('What is 10 mm/mV on an ECG?', 'The standard gain: 1 millivolt of electrical signal draws a 10 mm (2 large square) deflection.'),
        ('When is half gain used on an ECG?', 'Half gain (5 mm/mV) is used when QRS complexes are so tall that they overlap neighbouring leads, as in severe LVH.'),
        ('When is 50 mm/s paper speed used?', 'For very fast heart rates, to stretch the trace so hidden P waves or flutter waves are easier to see.'),
        ('How do you calculate heart rate from ECG paper?', 'For a regular rhythm, divide 300 by the large squares between two R waves, or 1,500 by the small squares.'),
        ('How do you calculate heart rate for an irregular rhythm?', 'Count the QRS complexes in 6 seconds and multiply by 10, or in a 10-second strip and multiply by 6.'),
        ('What is the 300 rule in ECG?', 'For a regular rhythm at 25 mm/s, heart rate is 300 divided by the number of large squares between two R waves: 1 = 300, 2 = 150, 3 = 100.'),
        ('What happens if the paper speed is wrong?', 'At 50 mm/s read as 25 mm/s, intervals look twice as long and the heart rate looks half the real value.'),
        ('What is the difference between 3, 6 and 12 channel ECG paper printouts?', 'All record 12 leads, but print 3, 6 or 12 leads side by side. More channels print a full report faster.'),
        ('Which ECG machines does Pulse supply?', 'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies 3, 6 and 12-channel ECG machines.'),
    ],
    sources=[
        f'<a href="{L_RATE}" {S}>ECG Rate Interpretation</a> (LITFL, Cadogan and Buttner, updated 17 November 2024)',
        f'<a href="{EMP}" {S}>Standard Electrocardiography</a> (McMaster Textbook of Internal Medicine, Sibbald, D&#261;browski and Le&#347;niak, last reviewed 2 June 2025)',
        f'<a href="{OEP}" {S}>ECG Paper Calibration, Grid Standards and Speed Settings</a> (Open Exam Prep CCT study guide, updated July 2026)',
    ],
    disclaimer=DISC,
    related=[
        rel('blog-ecg-normal-values-pr-qrs-qt.html', 'ECG Normal Values', 'ECG Normal Values'),
        rel('blog-sinus-tachycardia-ecg-axis.html', 'Sinus Tachycardia ECG Axis', 'Sinus Tachycardia and ECG Axis'),
        rel('blog-12-lead-ecg-electrode-placement.html', '12-Lead ECG Electrode Placement', '12-Lead ECG Electrode Placement'),
        rel('blog-ecg-test-price-india.html', 'ECG Test Price', 'ECG Test Price in India'),
    ],
    cta_t='Choosing an ECG machine?',
    cta_p='Get a quote for Pulse 3, 6 and 12-channel ECG machines.',
)

GUIDES += [SD, QW, EP]
