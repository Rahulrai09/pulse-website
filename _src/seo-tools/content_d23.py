CC_ARVC = 'https://my.clevelandclinic.org/health/diseases/16752-arrhythmogenic-right-ventricular-dysplasia-arvd'
L_ARVC = 'https://litfl.com/arrhythmogenic-right-ventricular-cardiomyopathy-arvc/'
L_EPS = 'https://litfl.com/epsilon-wave-ecg-library/'
L_HCA = 'https://litfl.com/hypercalcaemia-ecg-library/'
L_HYT = 'https://litfl.com/hypothermia-ecg-library/'
L_OSB = 'https://litfl.com/osborn-wave-j-wave-ecg-library/'
L_JER = 'https://litfl.com/junctional-escape-rhythm-ecg-library/'
L_AJR = 'https://litfl.com/accelerated-junctional-rhythm-ajr/'
SP_JR = 'https://pubmed.ncbi.nlm.nih.gov/29939537/'
L_DEX = 'https://litfl.com/dextrocardia-ecg-library/'
L_C024 = 'https://litfl.com/?p=177294'
L_LEAD = 'https://litfl.com/ecg-limb-lead-reversal-ecg-library/'
L_HYK = 'https://litfl.com/hyperkalaemia-ecg-library/'
L_T = 'https://litfl.com/t-wave-ecg-library/'
L_QT = 'https://litfl.com/qt-interval-ecg-library/'
L_TDP = 'https://litfl.com/?p=176804'
SP_TDP = 'https://www.statpearls.com/point-of-care/30274'

ECG12 = A('/critical-care/12-channel-ecg-machine/', 'Pulse 12-channel ECG machine')
ECG6 = A('/critical-care/6-channel-ecg-machine/', '6-channel ECG machine')
ECG3 = A('/critical-care/3-channel-ecg-machine/', '3-channel ECG machine')
MON5 = A('/critical-care/5-para-patient-monitor/', '5-para patient monitor')
MON7 = A('/critical-care/7-para-patient-monitor/', '7-para patient monitor')
PDM = A('/renal-care/pdm-6000/', 'PDM-6000 haemodialysis machine')
DISC = 'This guide is general information for learning, not medical advice. ECGs must be interpreted by a qualified doctor alongside symptoms and tests.'
BRAND = 'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies ECG machines and patient monitors.'
EQ = 'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ECG machines and patient monitors.'
CTA_T = 'Choosing an ECG machine?'
CTA_P = 'Get a quote for Pulse 3, 6 and 12-channel ECG machines and patient monitors.'

# ================================================================ 12 DEC
AR = dict(file='blog-epsilon-wave-arvc-ecg.html', banner='Epsilon Wave ARVC ECG',
    date_iso='2026-12-12', date_txt='December 12, 2026', topic='Epsilon Wave and ARVC on ECG',
    title='Epsilon Wave on ECG: ARVC Signs and Causes | Pulse',
    desc='What an epsilon wave is, where to see it on an ECG, and the other ECG signs of ARVC, an inherited heart muscle disease linked to sudden death.',
    h1='Epsilon Wave on ECG: Signs of ARVC Explained',
    deck='The epsilon wave is a tiny blip after the QRS, but it can point to ARVC, a heart muscle disease linked to sudden death in young people. Here is what to look for.',
    cat='Critical Care', cat_url='/critical-care.html', mid=CTA_T,
    snippet=('An <strong>epsilon wave</strong> is a small blip or wiggle at the <strong>end of the QRS</strong>, best seen in <strong>V1 to V3</strong>. '
             'It is the most specific ECG sign of <strong>ARVC</strong> (arrhythmogenic right ventricular cardiomyopathy), an inherited disease in which right ventricle muscle is replaced by fat. '
             'Other ARVC signs are <strong>T wave inversion in V1 to V3</strong> and runs of VT with an LBBB shape. ' + BRAND),
    body=f'''  <h2 id="at-a-glance">ARVC ECG Signs at a Glance</h2>
  {table(['ECG sign', 'How often in ARVC (LITFL)'], [
        ['T wave inversion in V1 to V3 (without RBBB)', 'About 85% of patients'],
        ['Epsilon wave (most specific sign)', 'About 50% of patients'],
        ['QRS widening in V1 to V3 over 110 ms', 'Common'],
        ['Slow S wave upstroke (55 ms) in V1 to V3', 'Common'],
        ['Frequent PVCs with LBBB shape (over 1,000 a day)', 'Common'],
        ['VT with LBBB shape', 'Episodes of fast rhythm'],
  ])}
  <p>All figures come from the LITFL ECG Library (Buttner and Burns, updated October 2024). See {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')} for comparison.</p>

  <h2 id="epsilon">What Is an Epsilon Wave?</h2>
  <p>An epsilon wave is a small deflection, a &ldquo;blip&rdquo; or &ldquo;wiggle&rdquo;, buried at the end of the QRS complex. On a standard 12-lead ECG it is best seen at the start of the ST segment in V1 and V2, and is usually present in V1 to V4. It comes from late activation of right ventricle muscle cells that are surrounded by fat. French cardiologist Guy Fontaine described it in 1977 and named it &ldquo;epsilon&rdquo; because it follows delta in the Greek alphabet.</p>
  <p>Epsilon waves are easy to miss. In a 2010 study by Wang and colleagues, quoted by LITFL, standard ECGs showed them in 38% of patients, rising to 50% with <strong>Fontaine leads</strong> and 66% with combined methods. Fontaine leads place the right arm electrode over the top of the breastbone, the left arm electrode over the xiphoid and the left leg electrode at the V4 position.</p>
<!--MID-->

  <h2 id="arvc">What Is ARVC?</h2>
  <p>ARVC (also called ARVD) is an inherited heart muscle disease, usually passed down in an autosomal dominant way. Fat replaces muscle in the wall of the right ventricle, which makes the heart prone to dangerous rhythms. LITFL gives these facts:</p>
  <ul>
    <li>It affects about <strong>1 in 5,000</strong> people.</li>
    <li>It is the <strong>second most common cause of sudden cardiac death in young people</strong>, after hypertrophic cardiomyopathy, and causes up to 10% of sudden cardiac deaths under 65.</li>
    <li>Symptoms are palpitations, fainting or cardiac arrest, often during <strong>exercise</strong>. Sudden death can be the first sign.</li>
    <li>There is usually a <strong>family history</strong> of sudden death.</li>
  </ul>
  <p>Cleveland Clinic adds that symptoms can start in the teens, diagnosis is usually made between 20 and 40, and each child of a parent with the dominant form has a 50% chance of inheriting it. It advises against competitive sport and suggests checking with a doctor before exercise.</p>

  <h2 id="tests">Tests and Treatment</h2>
  <ul>
    <li><strong>Echocardiogram</strong> is the first test and may show a large, weak right ventricle.</li>
    <li><strong>Cardiac MRI</strong> is preferred in many centres; it can show fat and scar in the heart wall.</li>
    <li>Lower-risk patients get medicines such as beta-blockers or amiodarone; LITFL notes sotalol is currently the most effective.</li>
    <li>High-risk patients need an <strong>ICD</strong> (implanted defibrillator). Ablation can help, but more than half of cases recur.</li>
  </ul>
  <p>We suggest that anyone with fainting during exercise, or a family history of sudden death, sees a cardiologist. For other causes of extra beats, see {A('/blog-pvc-vpc-ecg-ectopic-beats.html', 'PVC (VPC) on ECG')}; for VT, see {A('/blog-ecg-patterns-vt-svt-lbbb.html', 'ECG patterns')}.</p>

  <h2 id="other-causes">Other Causes of Epsilon Waves</h2>
  <p>LITFL lists posterior heart attack, right ventricular infarction, infiltrative heart disease and sarcoidosis as other causes. For when T wave inversion can be normal, see {A('/blog-t-wave-ecg-inverted-tall-abnormal.html', 'T wave on ECG')}.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Zoom in on the end of the QRS in V1 to V3; a clean, filtered trace helps.</li>
    <li>T wave inversion in V1 to V3 in an adult, without RBBB, deserves a second look.</li>
    <li>Frequent PVCs with an LBBB shape in a young person need review.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Small signals like epsilon waves need a clean, high-quality 12-lead trace. Pulse supplies ECG machines and patient monitors; see the {ECG12} and the {MON7}.</p>''',
    facts=['An epsilon wave is a small blip at the end of the QRS, best seen in V1 to V3.',
           'The epsilon wave is the most specific ECG sign of ARVC and is seen in about half of patients.',
           'T wave inversion in V1 to V3 without RBBB is seen in about 85% of ARVC patients.',
           'ARVC affects about 1 in 5,000 people and is the second most common cause of sudden cardiac death in young people.',
           EQ],
    faqs=[('What is an epsilon wave?', 'A small blip or wiggle at the end of the QRS complex, best seen in V1 to V3. It comes from late activation of right ventricle muscle.'),
          ('What does an epsilon wave mean?', 'It is the most specific ECG sign of ARVC. It can also occur with posterior or right ventricular infarction, infiltrative disease and sarcoidosis.'),
          ('Which leads show epsilon waves?', 'They are best seen in V1 and V2, and are usually present in V1 to V4.'),
          ('What is ARVC?', 'Arrhythmogenic right ventricular cardiomyopathy: an inherited disease in which fat replaces right ventricle muscle, causing dangerous heart rhythms.'),
          ('What are the ECG signs of ARVC?', 'T wave inversion in V1 to V3, epsilon waves, QRS widening in V1 to V3, frequent PVCs and VT with an LBBB shape.'),
          ('How common is ARVC?', 'LITFL gives a prevalence of about 1 in 5,000 people.'),
          ('Is ARVC dangerous?', 'Yes. It is the second most common cause of sudden cardiac death in young people, after hypertrophic cardiomyopathy.'),
          ('What are the symptoms of ARVC?', 'Palpitations, fainting or cardiac arrest, often during exercise. Sudden death can be the first sign.'),
          ('Is ARVC inherited?', 'Usually. In the dominant form each child of an affected parent has a 50% chance of inheriting it.'),
          ('How is ARVC diagnosed?', 'With an ECG, echocardiogram and cardiac MRI, which can show fat and scar in the right ventricle wall.'),
          ('How is ARVC treated?', 'With medicines such as beta-blockers, amiodarone or sotalol, ablation in some cases, and an ICD for high-risk patients.'),
          ('What are Fontaine leads?', 'A special placement with the right arm electrode over the top of the breastbone, the left arm over the xiphoid and the left leg at V4. It makes epsilon waves easier to see.'),
          ('Why are epsilon waves hard to see?', 'They are very small. In one study a standard ECG showed them in 38% of patients, and Fontaine leads raised this to 50%.'),
          ('Can people with ARVC exercise?', 'Cleveland Clinic advises against competitive sport and suggests checking with a doctor before exercise.'),
          ('Which equipment helps detect ARVC signs?', 'A high-quality 12-lead ECG and continuous monitoring. ' + EQ)],
    sources=[f'<a href="{L_ARVC}" {S}>Arrhythmogenic Right Ventricular Dysplasia (ARVD)</a> (LITFL ECG Library, Buttner and Burns, updated 28 October 2024)',
             f'<a href="{L_EPS}" {S}>Epsilon Wave</a> (LITFL ECG Library, Cadogan and Buttner, updated 24 September 2026)',
             f'<a href="{CC_ARVC}" {S}>Arrhythmogenic Right Ventricular Cardiomyopathy (ARVC)</a> (Cleveland Clinic, reviewed 23 September 2025)'],
    disclaimer=DISC,
    related=[rel('blog-pvc-vpc-ecg-ectopic-beats.html', 'PVC ECG', 'PVC (VPC) on ECG'),
             rel('blog-t-wave-ecg-inverted-tall-abnormal.html', 'T Wave ECG', 'T Wave on ECG'),
             rel('blog-ecg-patterns-vt-svt-lbbb.html', 'ECG Patterns', 'ECG Patterns: VT, SVT, LBBB'),
             rel('blog-q-wave-ecg-pathological.html', 'Q Wave ECG', 'Q Wave on ECG')],
    cta_t=CTA_T, cta_p=CTA_P)

HC = dict(file='blog-hypercalcemia-hypothermia-osborn-wave-ecg.html', banner='Osborn Wave ECG',
    date_iso='2026-12-12', date_txt='December 12, 2026', topic='Osborn Wave, Hypothermia and Hypercalcemia ECG',
    title='Osborn Wave ECG: Hypothermia and Hypercalcemia | Pulse',
    desc='How hypothermia and hypercalcemia change the ECG: the Osborn (J) wave, slow heart rate, long or short QT and shivering artefact, with key levels.',
    h1='Osborn Wave on ECG: Hypothermia and Hypercalcemia Changes',
    deck='A cold body and high blood calcium both change the ECG, and both can cause a hump at the end of the QRS called the Osborn wave. Here is how to spot them.',
    cat='Critical Care', cat_url='/critical-care.html', mid=CTA_T,
    snippet=('The <strong>Osborn wave (J wave)</strong> is a hump at the junction of the QRS and ST segment, positive in most leads and negative in aVR and V1. '
             'It is most typical of <strong>hypothermia</strong> (core temperature below 35 &deg;C), along with slow heart rate, a long QT and shivering artefact. '
             '<strong>Hypercalcemia</strong> mainly <strong>shortens the QT</strong>, and severe cases can also show Osborn waves. ' + BRAND),
    body=f'''  <h2 id="at-a-glance">Hypothermia vs Hypercalcemia on ECG</h2>
  {table(['', 'Hypothermia', 'Hypercalcemia'], [
        ['Main ECG change', 'Bradycardia, Osborn waves, long PR, QRS and QT', 'Short QT interval'],
        ['Osborn (J) wave', 'Classic; size grows as temperature falls', 'In severe cases'],
        ['Other', 'Shivering artefact, AF, junctional rhythm, AV block', 'VF reported in extreme cases'],
        ['Danger', 'VT, VF or asystole', 'Ventricular irritability, VF'],
  ])}
  <p>All figures come from the LITFL ECG Library (Burns and Buttner, updated October 2024). See {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal QT values')}.</p>

  <h2 id="osborn">What Is an Osborn Wave?</h2>
  <p>The J point is where the QRS ends and the ST segment begins. An <strong>Osborn wave</strong> (J wave) is a slow, rounded hump at this point. It is positive in most leads, negative in aVR and V1, and usually clearest in the chest leads. It is named after John Jay Osborn, who described it in cold dogs in 1953. LITFL notes it is most typical of hypothermia, usually below 30 &deg;C, but is not specific: hypercalcemia and acute ischaemia can also cause it.</p>

  <h2 id="hypothermia">Hypothermia on ECG</h2>
  {table(['Hypothermia', 'Core temperature'], [
        ['Mild', '32 to 35 &deg;C'], ['Moderate', '29 to 32 &deg;C'], ['Severe', 'Below 29 &deg;C'],
  ])}
  <p>LITFL lists these ECG changes:</p>
  <ul>
    <li><strong>Slow rhythms:</strong> marked sinus bradycardia, slow AF, slow junctional rhythms and first to third degree AV block. See {A('/blog-sinus-bradycardia-sinus-arrhythmia-ecg.html', 'sinus bradycardia')} and {A('/blog-heart-block-ecg-first-second-third-degree.html', 'heart block')}.</li>
    <li><strong>Osborn waves</strong>, whose height is roughly in proportion to how cold the patient is.</li>
    <li><strong>Long PR, QRS and QT intervals.</strong></li>
    <li><strong>Shivering artefact:</strong> a fuzzy baseline. It is not specific; any tremor, such as Parkinson&rsquo;s disease, can cause it.</li>
    <li>Extra ventricular beats and, in severe cases, cardiac arrest from VT, VF or asystole.</li>
  </ul>
  <p>For newborn care, see {A('/blog-newborn-hypothermia-radiant-warmer.html', 'newborn hypothermia and radiant warmers')}.</p>
<!--MID-->

  <h2 id="hypercalcemia">Hypercalcemia on ECG</h2>
  {table(['Calcium level (corrected)', 'mmol/L'], [
        ['Normal', '2.1 to 2.6'], ['Mild hypercalcemia', '2.7 to 2.9'], ['Moderate', '3.0 to 3.4'], ['Severe', 'Above 3.4'],
  ])}
  <ul>
    <li>The main ECG change is a <strong>short QT interval</strong>. LITFL shows an example with a QT of 260 ms.</li>
    <li>Severe hypercalcemia can show <strong>Osborn waves</strong> even at normal body temperature.</li>
    <li>Extreme levels can cause ventricular irritability and VF arrest.</li>
  </ul>
  <p>Common causes are hyperparathyroidism, myeloma, cancer spread to bone, other cancer-related syndromes, milk-alkali syndrome, sarcoidosis and too much vitamin D.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>A slow rate, Osborn waves and a fuzzy baseline together suggest hypothermia; check the core temperature.</li>
    <li>A very short QT should prompt a calcium check.</li>
    <li>Shivering artefact can hide P waves; we suggest repeating the trace once the patient is warmer or still.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Cold and critically ill patients need continuous ECG and temperature monitoring. Pulse supplies patient monitors and ECG machines; see the {MON7} and the {ECG12}.</p>''',
    facts=['The Osborn (J) wave is a hump at the end of the QRS, positive in most leads and negative in aVR and V1.',
           'Hypothermia is a core temperature below 35 degrees C; severe is below 29 degrees C.',
           'Hypothermia causes bradycardia, Osborn waves, long PR, QRS and QT intervals and shivering artefact.',
           'The main ECG change of hypercalcemia is a short QT; severe cases can show Osborn waves.',
           EQ],
    faqs=[('What is an Osborn wave?', 'A rounded hump at the J point, where the QRS meets the ST segment. It is positive in most leads and negative in aVR and V1.'),
          ('What causes Osborn waves?', 'Most often hypothermia. Severe hypercalcemia and acute ischaemia can also cause them.'),
          ('Is the Osborn wave the same as a J wave?', 'Yes. Osborn wave and J wave are two names for the same finding.'),
          ('Does the Osborn wave size matter?', 'In hypothermia, its height is roughly in proportion to how low the body temperature is.'),
          ('What temperature is hypothermia?', 'A core temperature below 35 degrees C: mild 32 to 35, moderate 29 to 32, severe below 29 degrees C.'),
          ('What are the ECG changes of hypothermia?', 'Slow heart rate, Osborn waves, long PR, QRS and QT intervals, shivering artefact, extra beats and, in severe cases, VT, VF or asystole.'),
          ('What is shivering artefact?', 'A fuzzy, shaky ECG baseline caused by muscle tremor. It is common in hypothermia but also seen with other tremors.'),
          ('Which slow rhythms occur in hypothermia?', 'Sinus bradycardia, slow atrial fibrillation, slow junctional rhythms and first to third degree AV block.'),
          ('What does hypercalcemia do to the ECG?', 'It mainly shortens the QT interval. Severe cases can show Osborn waves, and extreme levels can cause VF.'),
          ('What is a normal calcium level?', 'LITFL gives a normal corrected calcium of 2.1 to 2.6 mmol/L; above 3.4 is severe hypercalcemia.'),
          ('What causes hypercalcemia?', 'Hyperparathyroidism, myeloma, cancer in bone, milk-alkali syndrome, sarcoidosis and too much vitamin D.'),
          ('Does hypocalcemia change the ECG?', 'Yes, low calcium lengthens the QT interval, the opposite of high calcium.'),
          ('Can hypothermia cause cardiac arrest?', 'Yes. Severe hypothermia can lead to VT, VF or asystole.'),
          ('Which equipment helps monitor hypothermia?', 'A patient monitor with ECG and temperature, plus a 12-lead ECG. ' + EQ)],
    sources=[f'<a href="{L_HYT}" {S}>Hypothermia</a> (LITFL ECG Library, Burns and Buttner, updated 28 October 2024)',
             f'<a href="{L_HCA}" {S}>Hypercalcaemia</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
             f'<a href="{L_OSB}" {S}>Osborn Wave (J Wave)</a> (LITFL ECG Library, Cadogan and Buttner, updated 24 September 2026)',
             f'<a href="{L_QT}" {S}>QT Interval</a> (LITFL ECG Library, Burns and Buttner, updated 24 September 2026)'],
    disclaimer=DISC,
    related=[rel('blog-sinus-bradycardia-sinus-arrhythmia-ecg.html', 'Sinus Bradycardia ECG', 'Sinus Bradycardia and Arrhythmia'),
             rel('blog-ecg-normal-values-pr-qrs-qt.html', 'ECG Normal Values', 'ECG Normal Values'),
             rel('blog-hypokalemia-ecg-u-wave.html', 'Hypokalemia ECG U Wave', 'Hypokalemia and the U Wave'),
             rel('blog-heart-block-ecg-first-second-third-degree.html', 'Heart Block ECG', 'Heart Block on ECG')],
    cta_t='Choosing a patient monitor?', cta_p='Get a quote for Pulse patient monitors and 3, 6 and 12-channel ECG machines.')

JR = dict(file='blog-junctional-rhythm-ecg.html', banner='Junctional Rhythm ECG',
    date_iso='2026-12-12', date_txt='December 12, 2026', topic='Junctional Rhythm on ECG',
    title='Junctional Rhythm ECG: Escape, Accelerated, Causes | Pulse',
    desc='How junctional rhythm looks on an ECG: narrow QRS with hidden or inverted P waves, rate bands from junctional bradycardia to tachycardia, and causes.',
    h1='Junctional Rhythm on ECG: Escape and Accelerated Junctional Rhythms',
    deck='When the sinus node slows or stops, the AV junction can take over as the pacemaker. Here is how junctional rhythms look on an ECG and what causes them.',
    cat='Critical Care', cat_url='/critical-care.html', mid=CTA_T,
    snippet=('A <strong>junctional rhythm</strong> starts in the AV junction instead of the sinus node. The ECG shows a regular, <strong>narrow QRS</strong> (under 120 ms) with <strong>no normal P wave</strong> before it. '
             'By rate: <strong>junctional bradycardia under 40</strong>, <strong>junctional escape rhythm 40 to 60</strong>, <strong>accelerated junctional rhythm 60 to 100</strong> and <strong>junctional tachycardia over 100</strong> a minute. ' + BRAND),
    body=f'''  <h2 id="at-a-glance">Junctional Rhythms at a Glance</h2>
  {table(['Name', 'Heart rate (a minute)'], [
        ['Junctional bradycardia', 'Under 40'], ['Junctional escape rhythm', '40 to 60'],
        ['Accelerated junctional rhythm (AJR)', '60 to 100'], ['Junctional tachycardia', 'Over 100'],
  ])}
  <p>The rate bands come from the LITFL ECG Library (Burns and Buttner) and StatPearls. See {A('/blog-sinus-bradycardia-sinus-arrhythmia-ecg.html', 'normal sinus rhythm')} for comparison.</p>

  <h2 id="what-is">What Is a Junctional Rhythm?</h2>
  <p>Normally the sinus node sets the heart rate. The AV junction (the AV node and bundle of His) has its own slower backup pacemaker. When the sinus node slows or fails, or signals are blocked, the junction takes over. This is a protective &ldquo;escape&rdquo; rhythm. If the junction becomes overactive and beats faster than the sinus node, it is called an accelerated junctional rhythm.</p>

  <h2 id="ecg">ECG Features</h2>
  <ul>
    <li><strong>Narrow QRS</strong>, under 120 ms, because the signal still uses the normal conduction system (unless there is a bundle branch block).</li>
    <li><strong>Regular</strong> rhythm.</li>
    <li><strong>No normal P wave</strong> before each QRS. P waves may be hidden in the QRS, or may appear just before or just after it. These backward (retrograde) P waves are usually <strong>inverted in II, III and aVF</strong> and upright in aVR and V1.</li>
    <li>QRS complexes have no fixed link to any preceding P, flutter or fibrillation waves.</li>
  </ul>
<!--MID-->

  <h2 id="escape-causes">Causes of Junctional Escape Rhythm</h2>
  <p>LITFL lists conditions that let a junctional escape rhythm emerge:</p>
  <ul>
    <li>Severe sinus bradycardia, sinus arrest or sino-atrial exit block.</li>
    <li>High-grade second degree or third degree AV block; see {A('/blog-heart-block-ecg-first-second-third-degree.html', 'heart block')}.</li>
    <li>High potassium; see {A('/blog-hyperkalemia-ecg-changes.html', 'hyperkalemia on ECG')}.</li>
    <li>Poisoning with beta-blockers, calcium channel blockers or digoxin; see {A('/blog-digoxin-effect-toxicity-ecg.html', 'digoxin on ECG')}.</li>
  </ul>
  <p><strong>Regularised AF</strong> is a special case: AF with complete heart block, where a regular junctional escape rhythm takes over. LITFL notes it is typical of digoxin toxicity.</p>

  <h2 id="ajr">Accelerated Junctional Rhythm</h2>
  <p>Accelerated junctional rhythm happens when the junction becomes more active while the sinus node slows. LITFL names digoxin toxicity as the classic cause, along with drugs such as adrenaline and isoprenaline, heart ischaemia, myocarditis and heart surgery. It notes there may be AV dissociation, with the ventricles beating faster than the atria. A fast junctional rhythm can be hard to tell apart from re-entry SVTs such as AVNRT; see {A('/blog-ecg-patterns-vt-svt-lbbb.html', 'SVT on ECG')}.</p>

  <h2 id="significance">Is Junctional Rhythm Dangerous?</h2>
  <p>A junctional escape rhythm is the heart&rsquo;s backup system and can keep a patient alive when the sinus node fails. The concern is the underlying cause and whether the slow rate causes symptoms such as dizziness or fainting. We suggest a doctor reviews any new junctional rhythm, especially in patients on rate-slowing drugs or with kidney disease. Whether a pacemaker is needed is a cardiologist&rsquo;s decision; see {A('/blog-pacemaker-ecg-paced-rhythm.html', 'pacemaker ECG')}.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Narrow, regular QRS with no P wave before it: think junctional.</li>
    <li>Look just after the QRS for an inverted P wave.</li>
    <li>Measure the rate to name the rhythm correctly.</li>
    <li>Check medicines, potassium and digoxin level.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Slow or changing rhythms are easiest to judge on a long rhythm strip and continuous monitoring. Pulse supplies ECG machines and patient monitors; see the {ECG3} and the {MON5}.</p>''',
    facts=['A junctional rhythm starts in the AV junction and shows a narrow QRS with no normal P wave before it.',
           'Junctional escape rhythm runs at 40 to 60 a minute; accelerated junctional rhythm at 60 to 100.',
           'Junctional escape rhythms emerge with sinus failure, AV block, high potassium and some drug poisonings.',
           'Regularised AF (AF with complete heart block and a junctional escape) is typical of digoxin toxicity.',
           EQ],
    faqs=[('What is a junctional rhythm?', 'A heart rhythm that starts in the AV junction instead of the sinus node, usually as a backup when the sinus node slows or fails.'),
          ('What does junctional rhythm look like on an ECG?', 'A regular, narrow QRS with no normal P wave before it. P waves may be hidden or inverted just before or after the QRS.'),
          ('What is the rate of a junctional escape rhythm?', '40 to 60 beats a minute.'),
          ('What is junctional bradycardia?', 'A junctional rhythm under 40 beats a minute.'),
          ('What is accelerated junctional rhythm?', 'A junctional rhythm at 60 to 100 a minute, faster than the sinus node.'),
          ('What is junctional tachycardia?', 'A junctional rhythm over 100 beats a minute.'),
          ('Why are P waves inverted in junctional rhythm?', 'The atria are activated backwards from the AV junction, so retrograde P waves are usually inverted in II, III and aVF.'),
          ('What causes junctional escape rhythm?', 'Severe sinus bradycardia, sinus arrest, high-grade AV block, high potassium and poisoning with beta-blockers, calcium channel blockers or digoxin.'),
          ('What causes accelerated junctional rhythm?', 'Digoxin toxicity is the classic cause. Others are drugs such as adrenaline, heart ischaemia, myocarditis and heart surgery.'),
          ('Is junctional rhythm dangerous?', 'The rhythm itself is a backup, but the cause and any symptoms such as fainting matter. A doctor should review it.'),
          ('What is regularised AF?', 'Atrial fibrillation with complete heart block and a regular junctional escape rhythm, typical of digoxin toxicity.'),
          ('Is the QRS wide in junctional rhythm?', 'Usually not. It is narrow, under 120 ms, unless there is a bundle branch block.'),
          ('Does junctional rhythm need a pacemaker?', 'That is a cardiologist&rsquo;s decision. We suggest the cause, such as medicines or potassium, is checked first.'),
          ('Which equipment helps detect junctional rhythm?', 'A 12-lead ECG with a rhythm strip and continuous monitoring. ' + EQ)],
    sources=[f'<a href="{L_JER}" {S}>Junctional Escape Rhythm</a> (LITFL ECG Library, Burns and Buttner, updated 18 February 2025)',
             f'<a href="{L_AJR}" {S}>Accelerated Junctional Rhythm (AJR)</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
             f'<a href="{SP_JR}" {S}>Junctional Rhythm</a> (StatPearls, NCBI Bookshelf)'],
    disclaimer=DISC,
    related=[rel('blog-sinus-bradycardia-sinus-arrhythmia-ecg.html', 'Sinus Bradycardia ECG', 'Sinus Bradycardia and Arrhythmia'),
             rel('blog-heart-block-ecg-first-second-third-degree.html', 'Heart Block ECG', 'Heart Block on ECG'),
             rel('blog-digoxin-effect-toxicity-ecg.html', 'Digoxin ECG', 'Digoxin on ECG'),
             rel('blog-pacemaker-ecg-paced-rhythm.html', 'Pacemaker ECG', 'Pacemaker ECG')],
    cta_t=CTA_T, cta_p=CTA_P)

# ================================================================ 11 DEC
DX = dict(file='blog-dextrocardia-ecg.html', banner='Dextrocardia ECG',
    date_iso='2026-12-11', date_txt='December 11, 2026', topic='Dextrocardia on ECG',
    title='Dextrocardia ECG: Signs and Lead Reversal Check | Pulse',
    desc='How dextrocardia looks on an ECG (right axis, negative lead I, upright aVR, no R wave progression) and how to tell it from swapped arm electrodes.',
    h1='Dextrocardia on ECG: Signs and How to Tell It from Lead Reversal',
    deck='In dextrocardia the heart sits on the right side of the chest, and the ECG looks upside down. Here is how to recognise it, and how it differs from a simple electrode mix-up.',
    cat='Critical Care', cat_url='/critical-care.html', mid=CTA_T,
    snippet=('In <strong>dextrocardia</strong> the heart lies on the right side of the chest. The ECG shows <strong>right axis deviation</strong>, <strong>lead I fully negative</strong> (inverted P, QRS and T), <strong>upright complexes in aVR</strong>, and <strong>no R wave progression</strong> across the chest leads. '
             'Swapped arm electrodes look similar in the limb leads, but the chest leads stay normal. ' + BRAND),
    body=f'''  <h2 id="at-a-glance">Dextrocardia vs Arm Lead Reversal</h2>
  {table(['ECG feature', 'Dextrocardia', 'Left and right arm swapped'], [
        ['Lead I', 'Fully negative (P, QRS and T inverted)', 'Fully negative'],
        ['Lead aVR', 'Upright complexes', 'Upright complexes'],
        ['Axis', 'Right axis deviation', 'Appears to shift right'],
        ['Chest leads (V1 to V6)', 'No R wave progression; dominant S waves throughout', 'Normal R wave progression'],
  ])}
  <p>The features come from the LITFL ECG Library (Burns and Buttner). See {A('/blog-12-lead-ecg-electrode-placement.html', '12-lead electrode placement')} for normal positions.</p>

  <h2 id="what-is">What Is Dextrocardia?</h2>
  <p>Dextrocardia means the heart lies on the right side of the chest instead of the left. ECG electrodes are placed for a left-sided heart, so the trace looks unusual: almost as if it has been turned inside out. The good news is that the pattern is easy to recognise once you know it.</p>

  <h2 id="ecg">ECG Signs of Dextrocardia</h2>
  <ul>
    <li><strong>Right axis deviation</strong>; see {A('/blog-sinus-tachycardia-ecg-axis.html', 'ECG axis')}.</li>
    <li><strong>Global negativity in lead I:</strong> the P wave, QRS and T wave are all inverted.</li>
    <li><strong>Positive complexes in aVR</strong>, with upright P and T waves.</li>
    <li><strong>Absent R wave progression</strong> in the chest leads, with dominant S waves from V1 to V6, because the electrodes are placed over the wrong side of the heart.</li>
  </ul>
<!--MID-->

  <h2 id="vs-lead-reversal">Dextrocardia or Swapped Electrodes?</h2>
  <p>LITFL calls limb electrode misplacement a common cause of an abnormal ECG. Swapping the left and right arm electrodes makes the limb leads look like dextrocardia: lead I becomes fully inverted, aVR often becomes positive, leads II and III swap, and aVL and aVR swap, while aVF stays the same. LITFL explains the key difference: with arm lead reversal, the <strong>chest leads stay normal</strong>, with the usual R wave growth from V1 to V6. In true dextrocardia the chest leads lose their R waves too. If in doubt, we suggest checking the electrode positions and repeating the ECG.</p>

  <h2 id="right-sided">Recording a Right-Sided ECG</h2>
  <p>LITFL notes that the changes reverse when the chest electrodes are placed in a mirror-image position on the right side of the chest (V1R to V6R) and the left and right arm leads are swapped. This gives a trace that can be read in the usual way, which matters when looking for a heart attack in someone with dextrocardia.</p>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Negative lead I plus upright aVR: first check the arm electrodes.</li>
    <li>Then look at the chest leads: normal R wave progression means lead reversal; absent progression suggests dextrocardia.</li>
    <li>We suggest noting dextrocardia clearly on the report so future ECGs are recorded with right-sided leads.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Correct electrode placement prevents most mix-ups. Pulse supplies ECG machines with clear lead labels; see the {ECG12} and the {ECG6}. For other placement errors, see {A('/blog-q-wave-ecg-pathological.html', 'Q waves and lead errors')}.</p>''',
    facts=['Dextrocardia shows right axis deviation, a fully negative lead I, upright aVR and absent R wave progression.',
           'Swapped arm electrodes mimic dextrocardia in the limb leads, but the chest leads stay normal.',
           'Recording right-sided chest leads and swapping the arm leads reverses the dextrocardia pattern.',
           EQ],
    faqs=[('What is dextrocardia?', 'A condition in which the heart lies on the right side of the chest instead of the left.'),
          ('What does dextrocardia look like on an ECG?', 'Right axis deviation, a fully negative lead I, upright complexes in aVR and no R wave progression across the chest leads.'),
          ('What is global negativity in lead I?', 'The P wave, QRS and T wave in lead I are all inverted. It is seen in dextrocardia and with swapped arm electrodes.'),
          ('How do you tell dextrocardia from lead reversal?', 'Look at the chest leads. With swapped arm electrodes they are normal; in dextrocardia the R waves do not grow across V1 to V6.'),
          ('Why is there no R wave progression in dextrocardia?', 'The chest electrodes sit over the left side, away from the heart, so dominant S waves appear in all chest leads.'),
          ('How do you record an ECG in dextrocardia?', 'Place the chest leads in a mirror-image position on the right side of the chest and swap the left and right arm leads.'),
          ('Which leads change with arm lead reversal?', 'Lead I becomes inverted, leads II and III swap, aVL and aVR swap, and aVF stays the same.'),
          ('Is limb lead misplacement common?', 'Yes. LITFL calls accidental limb electrode misplacement a common cause of an abnormal ECG.'),
          ('What does a negative lead I mean?', 'Most often swapped arm electrodes. Dextrocardia is the other main cause.'),
          ('What does an upright aVR mean?', 'aVR is normally negative. An upright aVR suggests lead reversal or dextrocardia.'),
          ('Does aVF change with arm lead reversal?', 'No. Lead aVF stays the same when the left and right arm electrodes are swapped.'),
          ('Does dextrocardia cause right axis deviation?', 'Yes. Right axis deviation is one of its typical ECG signs.'),
          ('Should I repeat an ECG that looks like dextrocardia?', 'We suggest checking the electrode positions and repeating it, since swapped arm leads are a common cause.'),
          ('Which equipment helps avoid lead mix-ups?', 'An ECG machine with clearly labelled, colour-coded leads. ' + EQ)],
    sources=[f'<a href="{L_DEX}" {S}>Dextrocardia</a> (LITFL ECG Library, Nickson and Buttner, updated 18 July 2021)',
             f'<a href="{L_C024}" {S}>ECG Case 024: dextrocardia</a> (LITFL Top 100 ECG)',
             f'<a href="{L_LEAD}" {S}>ECG Limb Lead Reversal</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)'],
    disclaimer=DISC,
    related=[rel('blog-12-lead-ecg-electrode-placement.html', '12-Lead ECG Electrode Placement', '12-Lead ECG Electrode Placement'),
             rel('blog-sinus-tachycardia-ecg-axis.html', 'Sinus Tachycardia ECG Axis', 'Sinus Tachycardia and ECG Axis'),
             rel('blog-q-wave-ecg-pathological.html', 'Q Wave ECG', 'Q Wave on ECG'),
             rel('blog-ecg-paper-grid-speed-calibration.html', 'ECG Paper', 'ECG Paper Explained')],
    cta_t=CTA_T, cta_p=CTA_P)

HK = dict(file='blog-hyperkalemia-ecg-changes.html', banner='Hyperkalemia ECG',
    date_iso='2026-12-11', date_txt='December 11, 2026', topic='Hyperkalemia ECG Changes',
    title='Hyperkalemia ECG Changes: Peaked T to Sine Wave | Pulse',
    desc='How high potassium changes the ECG: peaked T waves, flat P waves, long PR, wide QRS, slow rhythms and the sine wave, with levels and who is at risk.',
    h1='Hyperkalemia ECG Changes: From Peaked T Waves to Sine Wave',
    deck='High potassium is one of the most dangerous salt problems, especially for kidney and dialysis patients. Here is how it shows on the ECG as levels rise.',
    cat='Critical Care', cat_url='/critical-care.html', mid=CTA_T,
    snippet=('<strong>Hyperkalemia</strong> is a blood potassium above 5.2 mmol/L. ECG changes usually start at <strong>6.0 mmol/L or more</strong>, beginning with <strong>tall, peaked T waves</strong>, then flat P waves, a long PR and a <strong>wide QRS</strong>. Above 9.0 mmol/L a <strong>sine wave</strong> pattern, VF or asystole can occur. '
             'The ECG does not always match the level, so a normal ECG does not rule it out. ' + BRAND),
    body=f'''  <h2 id="at-a-glance">Hyperkalemia at a Glance</h2>
  {table(['Severity', 'Potassium (mmol/L)'], [['Mild', '5.3 to 6.0'], ['Moderate', '6.0 to 6.9'], ['Severe', '7.0 or more']])}
  <p>All figures come from the LITFL ECG Library (Burns and Buttner, updated October 2024). Compare with {A('/blog-hypokalemia-ecg-u-wave.html', 'low potassium (hypokalemia)')}.</p>

  <h2 id="changes">ECG Changes as Potassium Rises</h2>
  <ul>
    <li><strong>First sign:</strong> T waves become taller. LITFL notes changes usually appear from about 6.0 mmol/L.</li>
    <li><strong>Peaked T waves:</strong> tall, narrow and symmetrically peaked. See {A('/blog-t-wave-ecg-inverted-tall-abnormal.html', 'T wave on ECG')}.</li>
    <li><strong>P wave flattening and widening, and a long PR interval.</strong></li>
    <li><strong>QRS widening</strong> with a bizarre shape.</li>
    <li><strong>Slow rhythms:</strong> sinus bradycardia, high-grade AV block with slow junctional or ventricular escape, and slow AF. See {A('/blog-junctional-rhythm-ecg.html', 'junctional rhythm')}.</li>
    <li><strong>Conduction blocks:</strong> bundle branch and fascicular blocks.</li>
    <li><strong>Above 9.0 mmol/L:</strong> a sine wave pattern (a sign that arrest is near), VF, PEA with a wide, bizarre rhythm, or asystole.</li>
  </ul>
<!--MID-->

  <h2 id="warning">Why the ECG Can Mislead</h2>
  <p>LITFL warns that potassium levels and ECG changes do not always match. Some patients with a fairly normal ECG still suffer sudden cardiac arrest from high potassium. It advises suspecting and treating hyperkalemia in any patient with a slow-rhythm PEA arrest, and in anyone with a new slow rhythm or AV block who has risk factors.</p>

  <h2 id="risk">Who Is at Risk?</h2>
  <ul>
    <li>People with <strong>kidney failure</strong> and patients on <strong>haemodialysis</strong>; see {A('/blog-dialysis-diet-potassium-phosphorus-fluid.html', 'dialysis diet and potassium')}.</li>
    <li>People taking <strong>ACE inhibitors, potassium-sparing diuretics or potassium supplements</strong>, especially in combination.</li>
    <li>Muscle breakdown (rhabdomyolysis).</li>
  </ul>
  <p>Dialysis removes extra potassium, which is one reason missed sessions are dangerous; see {A('/blog-when-is-dialysis-needed.html', 'when dialysis is needed')}.</p>

  <h2 id="vs-hypo">Hyperkalemia vs Hypokalemia</h2>
  {table(['', 'High potassium', 'Low potassium'], [
        ['T wave', 'Tall, peaked', 'Flat or inverted'], ['U wave', 'Not typical', 'Prominent'],
        ['QRS', 'Widens as levels rise', 'Not the main change'],
  ])}

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>In a kidney or dialysis patient, tall peaked T waves should prompt an urgent potassium check.</li>
    <li>A new slow rhythm or block in an at-risk patient: think potassium.</li>
    <li>A normal ECG does not rule out dangerous hyperkalemia; we suggest acting on the blood result.</li>
    <li>Do not rely on the machine&rsquo;s printed reading alone; we suggest a doctor always confirms it.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Dialysis Units</h2>
  <p>Dialysis units and ICUs need quick ECG access and continuous monitoring for high-potassium patients. Pulse supplies ECG machines, patient monitors and dialysis equipment; see the {ECG12}, the {MON5} and the {PDM}.</p>''',
    facts=['Hyperkalemia is a serum potassium above 5.2 mmol/L; severe is 7.0 mmol/L or more.',
           'ECG changes usually start from about 6.0 mmol/L, with taller, peaked T waves first.',
           'Rising potassium causes flat P waves, a long PR, wide QRS, slow rhythms and blocks.',
           'Above 9.0 mmol/L a sine wave pattern, VF, PEA or asystole can occur.',
           'Patients with kidney failure or on haemodialysis are at high risk.',
           EQ],
    faqs=[('What is hyperkalemia?', 'A high blood potassium level, above 5.2 mmol/L. Severe hyperkalemia is 7.0 mmol/L or more.'),
          ('What is the first ECG sign of hyperkalemia?', 'An increase in T wave height, leading to tall, peaked T waves.'),
          ('At what potassium level do ECG changes appear?', 'Usually from about 6.0 mmol/L, though the ECG does not always match the level.'),
          ('What are the ECG changes of hyperkalemia?', 'Peaked T waves, flat or wide P waves, a long PR, wide QRS, slow rhythms, AV and bundle branch blocks, and in severe cases a sine wave pattern.'),
          ('What is the sine wave pattern?', 'A very wide QRS merging with the T wave into a smooth wave, seen above about 9.0 mmol/L and a sign that arrest is near.'),
          ('Can hyperkalemia cause cardiac arrest?', 'Yes. Severe hyperkalemia can cause VF, PEA or asystole.'),
          ('Can you have dangerous hyperkalemia with a normal ECG?', 'Yes. LITFL warns that some patients with a fairly normal ECG still suffer sudden arrest.'),
          ('Does hyperkalemia cause a slow heart rate?', 'Yes. It can cause sinus bradycardia, AV block and slow junctional or ventricular escape rhythms.'),
          ('Who is at risk of hyperkalemia?', 'People with kidney failure, patients on haemodialysis, and those taking ACE inhibitors, potassium-sparing diuretics or potassium supplements.'),
          ('Why are dialysis patients at risk of high potassium?', 'Failing kidneys cannot remove potassium, so it builds up between dialysis sessions.'),
          ('What is the difference between hyperkalemia and hypokalemia on ECG?', 'High potassium gives peaked T waves and a wide QRS; low potassium gives flat T waves and prominent U waves.'),
          ('What do peaked T waves look like?', 'Tall, narrow and symmetrically peaked. LITFL calls them characteristic of hyperkalemia.'),
          ('Is hyperkalemia an emergency?', 'We suggest treating severe hyperkalemia, or any hyperkalemia with ECG changes, as an emergency in hospital.'),
          ('Which equipment helps detect hyperkalemia changes?', 'A 12-lead ECG and continuous monitoring. ' + EQ)],
    sources=[f'<a href="{L_HYK}" {S}>Hyperkalaemia</a> (LITFL ECG Library, Burns and Buttner, updated 8 October 2024)',
             f'<a href="{L_T}" {S}>T wave</a> (LITFL ECG Library, Burns, updated 24 September 2026)',
             f'<a href="{L_JER}" {S}>Junctional Escape Rhythm</a> (LITFL ECG Library, Burns and Buttner, updated 18 February 2025)'],
    disclaimer=DISC,
    related=[rel('blog-hypokalemia-ecg-u-wave.html', 'Hypokalemia ECG U Wave', 'Hypokalemia and the U Wave'),
             rel('blog-t-wave-ecg-inverted-tall-abnormal.html', 'T Wave ECG', 'T Wave on ECG'),
             rel('blog-when-is-dialysis-needed.html', 'When Is Dialysis Needed', 'When Is Dialysis Needed?'),
             rel('blog-ecg-patterns-vt-svt-lbbb.html', 'ECG Patterns', 'ECG Patterns: VT, SVT, LBBB')],
    cta_t=CTA_T, cta_p='Get a quote for Pulse ECG machines, patient monitors and dialysis equipment.')

QT = dict(file='blog-long-qt-torsades-de-pointes-ecg.html', banner='Long QT Torsades ECG',
    date_iso='2026-12-11', date_txt='December 11, 2026', topic='Long QT and Torsades de Pointes',
    title='Long QT and Torsades de Pointes on ECG | Pulse',
    desc='When the QTc is too long, causes of long QT, how torsades de pointes looks on an ECG, its triggers, and how the QT is measured and corrected.',
    h1='Long QT and Torsades de Pointes on ECG',
    deck='A long QT interval raises the risk of torsades de pointes, a twisting form of VT that can turn into VF. Here is how to measure the QT and spot the danger signs.',
    cat='Critical Care', cat_url='/critical-care.html', mid=CTA_T,
    snippet=('The QT interval is <strong>prolonged</strong> when the heart-rate-corrected QT (QTc) is <strong>over 440 ms in men or 460 ms in women</strong>. A <strong>QTc over 500 ms</strong> raises the risk of <strong>torsades de pointes</strong>, a polymorphic VT in which the QRS complexes <strong>twist around the baseline</strong>. '
             'Causes include low potassium, magnesium or calcium, some medicines, and inherited long QT syndrome. ' + BRAND),
    body=f'''  <h2 id="at-a-glance">QTc at a Glance</h2>
  {table(['QTc', 'Meaning (LITFL)'], [
        ['Over 440 ms (men) or 460 ms (women)', 'Prolonged'], ['Over 500 ms', 'Increased risk of torsades de pointes'], ['Under 350 ms', 'Abnormally short'],
  ])}
  <p>Figures come from the LITFL ECG Library (Burns and Buttner, updated September 2026) and StatPearls. See {A('/blog-ecg-normal-values-pr-qrs-qt.html', 'normal ECG values')}.</p>

  <h2 id="measure">How the QT Is Measured</h2>
  <ul>
    <li>Measure from the start of the QRS to the end of the T wave, in lead II or V5 to V6, using the lead with the longest QT.</li>
    <li>Measure several beats and take the longest.</li>
    <li>Include large U waves (over 1 mm) that merge with the T wave; leave out small separate ones.</li>
    <li>Correct for heart rate. The common <strong>Bazett formula</strong> is QTc = QT &divide; &radic;RR (RR in seconds). LITFL notes it works best between 60 and 100 a minute and over-corrects at fast rates, when Fridericia or Framingham formulas are preferred.</li>
  </ul>
  <p>For reading the paper grid, see {A('/blog-ecg-paper-grid-speed-calibration.html', 'ECG paper explained')}.</p>
<!--MID-->

  <h2 id="causes">Causes of a Long QT</h2>
  <ul>
    <li>Low potassium, low magnesium or low calcium; see {A('/blog-hypokalemia-ecg-u-wave.html', 'hypokalemia on ECG')}.</li>
    <li>Hypothermia; see {A('/blog-hypercalcemia-hypothermia-osborn-wave-ecg.html', 'hypothermia on ECG')}.</li>
    <li>Heart ischaemia, the period after cardiac arrest, and raised pressure in the skull.</li>
    <li>Many medicines and drugs.</li>
    <li><strong>Congenital long QT syndrome:</strong> inherited ion channel disorders linked to torsades and sudden death. StatPearls notes most are autosomal dominant (Romano-Ward syndrome); Jervell and Lange-Nielsen syndrome is a rare recessive form with deafness.</li>
  </ul>
  <p>A <strong>short QT</strong> has its own causes: high calcium, congenital short QT syndrome and digoxin effect; see {A('/blog-digoxin-effect-toxicity-ecg.html', 'digoxin on ECG')}.</p>

  <h2 id="torsades">Torsades de Pointes</h2>
  <ul>
    <li>A form of <strong>polymorphic VT</strong> that happens with a long QT. The QRS complexes change size and shape and seem to <strong>twist around the baseline</strong>.</li>
    <li>It is often triggered by an <strong>&ldquo;R on T&rdquo; PVC</strong> and is often <strong>pause-dependent</strong>, coming after a short-long-short pattern of beats. See {A('/blog-pvc-vpc-ecg-ectopic-beats.html', 'PVCs and R on T')}.</li>
    <li>LITFL notes rates over 220 a minute are more likely to turn into VF. StatPearls notes it may stop on its own or progress to VF.</li>
    <li>LITFL names magnesium, isoprenaline and overdrive pacing among treatment options; treatment is given in hospital.</li>
  </ul>

  <h2 id="tips">Reading Tips</h2>
  <ul>
    <li>Do not trust the machine&rsquo;s QTc blindly; we suggest checking it by hand, especially with U waves or a fast rate.</li>
    <li>We suggest reviewing the medicine list and checking potassium, magnesium and calcium for any long QTc.</li>
    <li>We suggest a cardiologist review for fainting with a long QT, or a family history of sudden death.</li>
    <li>We suggest monitoring patients with QTc over 500 ms who are on QT-prolonging medicines.</li>
  </ul>

  <h2 id="for-hospitals">For Hospitals and Clinics</h2>
  <p>Accurate QT measurement needs a clean 12-lead ECG, and high-risk patients need continuous monitoring. Pulse supplies ECG machines and patient monitors; see the {ECG12} and the {MON7}.</p>''',
    facts=['A QTc over 440 ms in men or 460 ms in women is prolonged; under 350 ms is abnormally short.',
           'A QTc over 500 ms is linked to an increased risk of torsades de pointes.',
           'Torsades de pointes is a polymorphic VT with QRS complexes that twist around the baseline, often triggered by R on T.',
           'Causes of a long QT include low potassium, magnesium or calcium, hypothermia, ischaemia, medicines and congenital long QT syndrome.',
           EQ],
    faqs=[('What is a long QT interval?', 'A heart-rate-corrected QT (QTc) over 440 ms in men or 460 ms in women.'),
          ('What QTc is dangerous?', 'A QTc over 500 ms is linked to an increased risk of torsades de pointes.'),
          ('How is QTc calculated?', 'The Bazett formula is QTc = QT divided by the square root of the RR interval in seconds. Other formulas are better at fast or slow rates.'),
          ('Which lead is used to measure QT?', 'Lead II or V5 to V6, using the lead with the longest QT, measured over several beats.'),
          ('What causes a long QT?', 'Low potassium, magnesium or calcium, hypothermia, ischaemia, the period after cardiac arrest, raised pressure in the skull, many medicines and congenital long QT syndrome.'),
          ('What is torsades de pointes?', 'A polymorphic VT linked to a long QT, in which QRS complexes change shape and seem to twist around the baseline.'),
          ('What triggers torsades de pointes?', 'Often an R on T PVC, typically after a short-long-short pattern of beats.'),
          ('Can torsades de pointes stop on its own?', 'Yes, it may stop by itself, but it can also turn into ventricular fibrillation.'),
          ('How is torsades de pointes treated?', 'In hospital. LITFL names magnesium, isoprenaline and overdrive pacing among the options.'),
          ('What is congenital long QT syndrome?', 'Inherited ion channel disorders that lengthen the QT and raise the risk of torsades and sudden death.'),
          ('What is Romano-Ward syndrome?', 'The common, autosomal dominant form of congenital long QT syndrome.'),
          ('What is a short QT?', 'A QTc under 350 ms, caused by high calcium, congenital short QT syndrome or digoxin effect.'),
          ('Can medicines prolong the QT?', 'Yes. Many medicines can, so the medicine list should be checked for any long QTc.'),
          ('Which equipment helps measure the QT?', 'A clean 12-lead ECG and continuous monitoring for high-risk patients. ' + EQ)],
    sources=[f'<a href="{L_QT}" {S}>QT Interval</a> (LITFL ECG Library, Burns and Buttner, updated 24 September 2026)',
             f'<a href="{L_TDP}" {S}>Polymorphic VT and Torsades de Pointes</a> (LITFL ECG Library, Buttner and Burns)',
             f'<a href="{SP_TDP}" {S}>Torsade de Pointes</a> (StatPearls, updated 27 November 2026)'],
    disclaimer=DISC,
    related=[rel('blog-ecg-normal-values-pr-qrs-qt.html', 'ECG Normal Values', 'ECG Normal Values'),
             rel('blog-hypokalemia-ecg-u-wave.html', 'Hypokalemia ECG U Wave', 'Hypokalemia and the U Wave'),
             rel('blog-pvc-vpc-ecg-ectopic-beats.html', 'PVC ECG', 'PVC (VPC) on ECG'),
             rel('blog-ecg-patterns-vt-svt-lbbb.html', 'ECG Patterns', 'ECG Patterns: VT, SVT, LBBB')],
    cta_t=CTA_T, cta_p=CTA_P)

GUIDES += [AR, HC, JR, DX, HK, QT]
