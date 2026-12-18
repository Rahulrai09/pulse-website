NKF_D = 'https://www.kidney.org/kidney-topics/dialysis'
NID_HD = 'https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/hemodialysis'
NID_PD = 'https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/peritoneal-dialysis'
PIB_D = 'https://pib.gov.in/PressReleasePage.aspx?PRID=1797696'
LIP_IN = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8423207'
LIP_SA = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8570358'
LIP_SM = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5561710'
SP_TR = 'https://www.statpearls.com/point-of-care/30433'
CC_TR = 'https://my.clevelandclinic.org/health/procedures/tracheostomy'

PDM = A('/renal-care/pdm-6000/', 'PDM-6000 haemodialysis machine')
DIALYSER = A('/renal-care/dialysers/', 'dialysers')
PDCATH = A('/renal-care/pd-cath/', 'PD catheters')
PICODE = A('/aesthetics/pi-code/', 'Pi-Code picosecond laser')
VENT = A('/critical-care/icu-ventilator/', 'Pulse ICU ventilator')
MON7 = A('/critical-care/7-para-patient-monitor/', '7-para patient monitor')
CART = A('/hospital-setup/crash-cart/', 'Pulse crash cart')

EQ_R = 'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies haemodialysis machines, dialysers and peritoneal dialysis products.'
EQ_A = 'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies picosecond and other aesthetic lasers to clinics.'
EQ_C = 'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ICU ventilators, patient monitors and crash carts.'
BR_R = 'This guide is by Pulse (pulseio.in), a Bengaluru manufacturer of haemodialysis machines, dialysers and peritoneal dialysis products.'
BR_A = 'This guide is by Pulse (pulseio.in), a Bengaluru manufacturer of aesthetic lasers for clinics.'
BR_C = 'This guide is by Pulse (pulseio.in), a Bengaluru manufacturer of ICU ventilators, patient monitors and hospital equipment.'
DISC_M = 'This guide is general information, not medical advice. Treatment decisions must be made with a qualified doctor.'

# ================================================================ WHAT IS DIALYSIS (25 Sep)
DI = dict(file='blog-what-is-dialysis-meaning-types-process.html', banner='What Is Dialysis',
    date_iso='2026-09-25', date_txt='September 25, 2026', topic='What Is Dialysis: Meaning, Types and Process',
    title='What Is Dialysis? Meaning, Types and Process | Pulse',
    desc='Dialysis meaning in plain words, haemodialysis vs peritoneal dialysis, what happens in a session, life expectancy on dialysis and free dialysis in India.',
    h1='What Is Dialysis? Meaning, Types and Process Explained',
    deck='Dialysis takes over part of the kidneys\u2019 work when they fail. This guide answers the questions families ask first, in the order they usually ask them.',
    cat='Renal Care', cat_url='/renal-care.html', mid='Planning a dialysis unit?',
    snippet=('<strong>Dialysis</strong> is a treatment that cleans the blood when the kidneys can no longer do it: it removes waste and extra fluid and keeps potassium, sodium and other minerals at safe levels. '
             'There are two main types: <strong>haemodialysis</strong>, where a machine filters the blood outside the body, usually <strong>3 times a week for about 4 hours</strong>, and <strong>peritoneal dialysis</strong>, where the lining of the belly does the filtering, with <strong>4 to 6 exchanges a day</strong> or a night-time machine. '
             'Dialysis is usually needed when about <strong>10 to 15% of kidney function</strong> remains. It is not a cure. ' + BR_R),
    body=f'''  <h2 id="meaning">Dialysis Meaning, in One Paragraph</h2>
  <p>Healthy kidneys filter the blood all day. When they fail, waste and water build up, and minerals such as potassium go out of balance. <strong>Dialysis does part of that filtering job artificially.</strong> The National Kidney Foundation (NKF) lists three jobs: remove extra fluid and waste, keep potassium, sodium, calcium and bicarbonate at safe levels, and help control blood pressure. NIDDK notes it replaces only part of what kidneys do, which is why diet, fluid limits and medicines still matter.</p>

  <h2 id="when">When Is Dialysis Needed?</h2>
  {table(['Situation', 'Is dialysis permanent?'], [
        ['<strong>Acute kidney injury</strong> &ndash; kidneys fail suddenly over hours or days, usually in hospital', 'Often short-term, until the kidneys recover (NKF)'],
        ['<strong>Kidney failure (end-stage kidney disease)</strong> &ndash; about 10 to 15% of kidney function left, eGFR below 15', 'Lifelong, unless the person gets a kidney transplant'],
  ])}
  <p>For the tests and symptoms doctors use to decide, see {A('/blog-when-is-dialysis-needed.html', 'when is dialysis needed')}.</p>

  <h2 id="types">Haemodialysis vs Peritoneal Dialysis, Side by Side</h2>
  {table(['', 'Haemodialysis (HD)', 'Peritoneal dialysis (PD)'], [
        ['Where blood is cleaned', 'Outside the body, in a filter called a dialyser (&ldquo;artificial kidney&rdquo;)', 'Inside the body, using the lining of the belly (peritoneum)'],
        ['Access needed', 'AV fistula, AV graft or a catheter', 'A soft catheter in the belly, placed a few weeks before starting'],
        ['How often', 'Usually 3 sessions a week, about 4 hours each, at a centre', 'CAPD: 4 or more hand exchanges a day, each about 30&ndash;40 minutes; APD: a machine cycles 3&ndash;5 times overnight'],
        ['Where', 'Dialysis centre (most common) or at home with a trained partner', 'At home, at work or while travelling'],
        ['Common problems', 'Access infection or clots, cramps, low blood pressure, tiredness after sessions', 'Exit-site infection and peritonitis, hernia, weight gain'],
  ])}
  <p>Facts in this table are from NIDDK and NKF. NKF says all types are equally effective; the choice depends on health, lifestyle and support at home. More detail: {A('/blog-pd-vs-hemodialysis-2025-evidence.html', 'PD vs haemodialysis')}.</p>
<!--MID-->

  <h2 id="session">What Happens in a Haemodialysis Session</h2>
  <ol>
    <li><strong>Needles:</strong> two needles go into the fistula or graft (numbing cream or spray is available), or the catheter is connected.</li>
    <li><strong>Filtering:</strong> the machine pumps blood through the dialyser. NIDDK says it moves almost a pint of blood a minute, while dialysis fluid flows the other way and carries waste out.</li>
    <li><strong>Monitoring:</strong> the machine watches pressures and fluid removal and alarms if a needle or line comes loose. See {A('/blog-dialysis-machine-alarms-explained.html', 'dialysis machine alarms')}.</li>
    <li><strong>Finish:</strong> the blood is returned and the needles are removed. NIDDK notes many people feel tired for several hours after a centre session.</li>
  </ol>
  <p>How the machine itself works is explained in {A('/blog-how-dialysis-machine-works.html', 'how a dialysis machine works')}.</p>

  <h2 id="peritoneal">What a Peritoneal Dialysis Exchange Looks Like</h2>
  <p>Fresh dialysis fluid (bags of 1.5 to 3 litres) runs into the belly through the catheter, stays for a &ldquo;dwell&rdquo; of several hours while waste moves into it, then drains out into an empty bag. NIDDK says this is repeated four to six times a day by hand (CAPD), or done by a cycler machine during sleep (APD). Cloudy drained fluid, belly pain or fever can mean peritonitis and needs a call to the PD team.</p>

  <h2 id="myths">Common Questions, Straight Answers</h2>
  {table(['Question', 'Short answer (source)'], [
        ['Is dialysis a cure?', 'No. It does part of the kidney&rsquo;s work; only a transplant replaces the kidney (NKF, NIDDK).'],
        ['Does dialysis hurt?', f'The needles can hurt; the treatment itself is described as painless (NKF). See {A("/blog-is-dialysis-painful-side-effects.html", "is dialysis painful")}.'],
        ['How long can someone live on dialysis?', 'NKF gives an average of 5 to 10 years, and many people live 20 or 30 years; it depends on other health problems and following the plan.'],
        ['Can people on dialysis work and travel?', 'Many return to work; travel is possible by booking a session at a centre in advance (NKF).'],
  ])}

  <h2 id="india">Dialysis in India: Free Options and Cost</h2>
  <p>The Pradhan Mantri National Dialysis Programme, launched in 2016, gives <strong>free dialysis to below-poverty-line patients at district hospitals</strong>. A PIB release of February 2022 said it was running in 569 districts with 1,045 centres and 7,129 haemodialysis machines. Kidney treatment is also covered under Ayushman Bharat PM-JAY. For private and government rates, see {A('/blog-dialysis-cost-per-session-india.html', 'dialysis cost per session in India')}.</p>

  <h2 id="for-hospitals">For Hospitals Planning a Dialysis Unit</h2>
  <p>A dialysis unit needs machines, dialysers, water treatment and trained staff. Pulse makes the {PDM}, {DIALYSER} and {PDCATH}. See {A('/blog-dialysis-unit-setup-cost-india.html', 'dialysis unit setup cost')}.</p>''',
    facts=['Dialysis removes waste and extra fluid from the blood and keeps minerals at safe levels when the kidneys fail.',
           'Haemodialysis is usually done 3 times a week for about 4 hours; peritoneal dialysis uses 4 to 6 exchanges a day or a night-time cycler.',
           'Dialysis is usually needed when about 10 to 15% of kidney function remains (eGFR below 15).',
           'The National Kidney Foundation gives an average life expectancy on dialysis of 5 to 10 years, with many people living 20 or 30 years.',
           EQ_R],
    faqs=[('What is the meaning of dialysis?', 'A treatment that cleans the blood when the kidneys fail: it removes waste and extra fluid and keeps minerals such as potassium at safe levels.'),
          ('What are the types of dialysis?', 'Haemodialysis, where a machine filters blood outside the body, and peritoneal dialysis, where the lining of the belly filters it inside the body.'),
          ('When is dialysis needed?', 'In kidney failure, when about 10 to 15% of kidney function remains (eGFR below 15), or for a short time in sudden kidney injury.'),
          ('How long does a dialysis session take?', 'Centre haemodialysis is usually about 4 hours, 3 times a week. A hand peritoneal dialysis exchange takes about 30 to 40 minutes.'),
          ('What is the process of haemodialysis?', 'Blood is drawn through a fistula, graft or catheter, pumped through a dialyser where waste passes into dialysis fluid, and returned to the body.'),
          ('What is peritoneal dialysis?', 'Dialysis fluid is run into the belly through a catheter, left to absorb waste for several hours, then drained. It is repeated 4 to 6 times a day or overnight by a machine.'),
          ('Is dialysis permanent?', 'For kidney failure it is lifelong unless the person gets a transplant. After sudden kidney injury it may be short-term.'),
          ('Is dialysis a cure for kidney failure?', 'No. It does part of the kidneys&rsquo; work but does not repair them.'),
          ('How long can a person live on dialysis?', 'The National Kidney Foundation gives an average of 5 to 10 years, and many people live 20 or 30 years.'),
          ('Is dialysis painful?', 'The needle insertion can hurt, but the treatment itself is described as painless. Cramps and low blood pressure can happen during sessions.'),
          ('Which is better, haemodialysis or peritoneal dialysis?', 'The National Kidney Foundation says all types are equally effective. The choice depends on health, lifestyle and home support.'),
          ('What is an AV fistula?', 'A joining of an artery and a vein, usually in the arm, made by surgery for haemodialysis. NIDDK calls it the best long-term access.'),
          ('Is dialysis free in India?', 'Under the Pradhan Mantri National Dialysis Programme, below-poverty-line patients get free dialysis at district hospitals. Kidney treatment is also covered under PM-JAY.'),
          ('Can people on dialysis work?', 'Many can. Travel is possible by booking a session at a centre in advance.'),
          ('Which equipment does a dialysis centre need?', 'Haemodialysis machines, dialysers, water treatment and patient chairs or beds. ' + EQ_R)],
    sources=[f'<a href="{NKF_D}" {S}>Dialysis</a> (National Kidney Foundation, last updated 2 January 2023)',
             f'<a href="{NID_HD}" {S}>Hemodialysis</a> and <a href="{NID_PD}" {S}>Peritoneal Dialysis</a> (NIDDK, US National Institutes of Health, reviewed January 2018)',
             f'<a href="{PIB_D}" {S}>Pradhan Mantri National Dialysis Programme</a> (Press Information Bureau, Ministry of Health, 11 February 2022)'],
    disclaimer=DISC_M,
    related=[rel('blog-when-is-dialysis-needed.html', 'When Is Dialysis Needed', 'When Is Dialysis Needed?'),
             rel('blog-dialysis-cost-per-session-india.html', 'Dialysis Cost per Session', 'Dialysis Cost per Session in India'),
             rel('blog-is-dialysis-painful-side-effects.html', 'Is Dialysis Painful', 'Is Dialysis Painful?'),
             rel('blog-av-fistula-vs-catheter-dialysis.html', 'AV Fistula vs Catheter', 'AV Fistula vs Catheter')],
    cta_t='Planning a dialysis unit?', cta_p='Get a quote for Pulse haemodialysis machines, dialysers and PD products.')

# ================================================================ LIP PIGMENTATION (26 Sep)
LP = dict(file='blog-lip-pigmentation-treatment.html', banner='Lip Pigmentation Treatment',
    date_iso='2026-09-26', date_txt='September 26, 2026', topic='Lip Pigmentation Treatment',
    title='Lip Pigmentation Treatment: Causes and Laser | Pulse',
    desc='Why lips turn dark, which cause needs which treatment, what laser studies on Indian skin found, how many sessions it takes, side effects and aftercare.',
    h1='Lip Pigmentation Treatment: Causes, Laser Results and Aftercare',
    deck='Dark lips have many causes, from smoking and medicines to genes. The right treatment depends on the cause, so this guide starts there and then looks at what the laser studies actually found.',
    cat='Aesthetics', cat_url='/aesthetics.html', mid='Adding pigmentation lasers to your clinic?',
    snippet=('<strong>Lip pigmentation</strong> (dark lips) can come from genes, smoking, some medicines, inflammation, freckles or lentigines, and rarely from medical syndromes or cancer, so a doctor should check the cause first. '
             'The most studied treatment is the <strong>Q-switched Nd:YAG laser</strong>: in an Indian study of 20 patients, pigmentation cleared in an average of <strong>2.5 sessions</strong> four weeks apart, with no scarring. '
             'Stopping the trigger, such as smoking, and daily lip sunscreen help keep results. ' + BR_A),
    body=f'''  <h2 id="cause-first">Start With the Cause: Cause-to-Treatment Matcher</h2>
  {table(['Likely cause', 'Clues', 'What usually helps'], [
        ['Smoking (&ldquo;smoker&rsquo;s melanosis&rdquo;)', 'Brown-black patches on lips or gums in a tobacco user', 'Stopping or cutting down smoking, then laser if it persists'],
        ['Medicines', 'Darkening after long use of drugs such as minocycline, some chemotherapy drugs or tricyclic antidepressants', 'Doctor review of the medicine; laser only after that'],
        ['Genetic / physiological dark lips', 'Even darkness on both lips since youth, common in Fitzpatrick skin types III&ndash;V', 'Q-switched laser; results vary'],
        ['Freckles, lentigines, labial melanotic macule', 'Flat, well-defined brown spots', 'Q-switched laser works well'],
        ['After inflammation (PIH)', 'Darkening after lip eczema, cold sores or allergy to lip products', 'Treat the trigger first; laser later if needed'],
        ['Medical causes', 'Many spots on lips, mouth or fingers, or other symptoms', 'Doctor check for conditions such as Addison&rsquo;s disease or Peutz&ndash;Jeghers syndrome'],
  ])}
  <p>Causes are from two dermatology studies: Kerkar and colleagues (2021, India) and Al-Haddab and colleagues (2021). Both stress ruling out cancer first: a single new, uneven or changing dark spot on the lip needs a doctor and sometimes a biopsy, not a laser.</p>

  <h2 id="what-studies-found">What the Laser Studies Found</h2>
  {table(['Study', 'Patients', 'Laser and sessions', 'Result'], [
        ['Kerkar et al., <em>J Cutan Aesthet Surg</em> 2021 (India)', '20, skin types III&ndash;V', '532 nm Q-switched Nd:YAG, average 2.5 sessions, 4 weeks apart', '35% excellent (over 75% clearance), 35% good; 2 recurred by 3 months; no scarring'],
        ['Al-Haddab et al., <em>J Clin Aesthet Dermatol</em> 2021', '24 women', '532 nm Q-switched Nd:YAG, 4 sessions, 2 weeks apart', '58% moderate to excellent improvement; 25% had worsening or mottling'],
        ['Shetty and Pai, <em>J Cutan Aesthet Surg</em> 2017 (smoker&rsquo;s lip)', '1', '1064 nm Q-switched Nd:YAG, 1 session', 'Clear by 4 weeks; no recurrence at 7 months'],
  ])}
  <p><strong>Our reading:</strong> the laser works best for spots and smoker&rsquo;s pigment, and less predictably for even, genetic darkening. Small studies, so ask your dermatologist about their own results on skin like yours.</p>
<!--MID-->

  <h2 id="session">What a Session Is Like</h2>
  <ul>
    <li>A numbing cream is applied for about an hour (as in the Indian study).</li>
    <li>The treated area turns white straight after the laser pulses.</li>
    <li>Mild swelling usually settles within about 30 minutes; thin crusts flake off in about a week.</li>
    <li>People who get cold sores were given antiviral tablets before and after treatment in both studies.</li>
  </ul>

  <h2 id="side-effects">Side Effects to Know</h2>
  <p>Reported side effects were swelling, pain or burning, itching, dryness, crusting, small blisters, minor bleeding, bruising, and light patches (hypopigmentation). In the 2021 Saudi study, a quarter of patients had worsening or uneven colour, which is why test patches and conservative settings matter on darker skin. See also {A('/blog-pico-laser-side-effects.html', 'pico laser side effects')}.</p>

  <h2 id="aftercare">Aftercare Checklist</h2>
  <ul>
    <li>Cold packs for swelling on the first day.</li>
    <li>The ointment your doctor prescribes for a few days (the studies used a mild steroid with an antibiotic).</li>
    <li><strong>Lip balm with sunscreen every day</strong>, and less sun exposure.</li>
    <li>Do not pick the crusts.</li>
    <li>Stop or cut down smoking; we suggest avoiding new lip products until the lips have healed.</li>
  </ul>

  <h2 id="pico-vs-qs">Q-Switched or Picosecond Laser?</h2>
  <p>The lip studies above used Q-switched Nd:YAG lasers. Picosecond lasers use even shorter pulses and are used for pigment and tattoos; compare them in {A('/blog-pico-laser-treatment.html', 'pico laser treatment')} and, for costs, {A('/blog-pigmentation-laser-treatment-cost-india.html', 'pigmentation laser treatment cost')}.</p>

  <h2 id="for-clinics">For Skin Clinics</h2>
  <p>Lip pigmentation is a common request in Indian clinics. Pulse supplies the {PICODE} for pigment and tattoo work. See {A('/blog-picosecond-laser-price-india.html', 'picosecond laser machine price')}.</p>''',
    facts=['Lip pigmentation can come from smoking, medicines, genetics, inflammation, freckles or lentigines, and rarely from medical syndromes or cancer.',
           'In an Indian study of 20 patients, a 532 nm Q-switched Nd:YAG laser cleared lip pigmentation in an average of 2.5 sessions, with no scarring.',
           'In a 2021 study of 24 women, 58% improved moderately to excellently, but 25% had worsening or mottling.',
           'Daily lip sunscreen and stopping smoking help keep results.',
           EQ_A],
    faqs=[('What causes lip pigmentation?', 'Smoking, some medicines, genetics, inflammation, freckles or lentigines, and rarely conditions such as Addison disease, Peutz-Jeghers syndrome or cancer.'),
          ('What is the best treatment for lip pigmentation?', 'It depends on the cause. Stopping the trigger comes first; the most studied procedure is the Q-switched Nd:YAG laser.'),
          ('How many laser sessions are needed for dark lips?', 'In an Indian study, an average of 2.5 sessions four weeks apart. Smoker&rsquo;s pigment has cleared in a single session.'),
          ('Is lip laser treatment permanent?', 'Results can last, but pigment can return: 2 of 20 patients in one study had recurrence by 3 months. Sunscreen and avoiding triggers help.'),
          ('Is laser treatment for lips painful?', 'A numbing cream is used. Patients in one study rated pain about 4 out of 10.'),
          ('What are the side effects of lip laser treatment?', 'Swelling, burning, itching, dryness, crusting, small blisters, minor bleeding, bruising and light or uneven patches.'),
          ('What is smoker&rsquo;s melanosis?', 'Brown-black pigmentation of the lips or gums in tobacco users, first described in 1977. One report found it in 22% of smokers.'),
          ('Does lip pigmentation go away after quitting smoking?', 'It may fade with less smoking, but it can persist: in one reported case it was still present a year after quitting. Laser can treat what remains.'),
          ('Can medicines darken the lips?', 'Yes. Long use of some drugs, such as minocycline, some chemotherapy drugs and tricyclic antidepressants, can cause it.'),
          ('Which laser is used for lip pigmentation?', 'The studies used 532 nm or 1064 nm Q-switched Nd:YAG lasers. Picosecond lasers are also used for pigment.'),
          ('When should a dark spot on the lip be checked by a doctor?', 'Any single new, uneven or changing dark spot should be checked, and sometimes biopsied, before any cosmetic treatment.'),
          ('What aftercare is needed after lip laser?', 'Cold packs, the prescribed ointment for a few days, daily lip sunscreen and not picking crusts.'),
          ('Can people who get cold sores have lip laser?', 'Yes, but in the studies they were given antiviral tablets before and after treatment.'),
          ('Which lasers do clinics use for pigmentation?', 'Q-switched and picosecond lasers. ' + EQ_A)],
    sources=[f'<a href="{LIP_IN}" {S}>Efficacy of 532-nm Q-switched Nd:YAG Laser in the Treatment of Lip Melanosis</a> (Kerkar et al., <em>Journal of Cutaneous and Aesthetic Surgery</em>, April&ndash;June 2021)',
             f'<a href="{LIP_SA}" {S}>Q-switched 532-nm Nd:YAG Laser in the Treatment of Lip Hyperpigmentation: A Pilot Study</a> (Al-Haddab et al., <em>Journal of Clinical and Aesthetic Dermatology</em>, 1 July 2021)',
             f'<a href="{LIP_SM}" {S}>Aesthetic Correction of Smoker&rsquo;s Lip Using 1064 nm Q-switched Nd:YAG Laser</a> (Shetty and Pai, <em>Journal of Cutaneous and Aesthetic Surgery</em>, April&ndash;June 2017)'],
    disclaimer=DISC_M,
    related=[rel('blog-pigmentation-laser-treatment-cost-india.html', 'Pigmentation Laser Treatment Cost', 'Pigmentation Laser Treatment Cost'),
             rel('blog-pico-laser-treatment.html', 'Pico Laser Treatment', 'Pico Laser Treatment'),
             rel('blog-pico-laser-side-effects.html', 'Pico Laser Side Effects', 'Pico Laser Side Effects'),
             rel('blog-picosecond-laser-price-india.html', 'Picosecond Laser Price', 'Picosecond Laser Machine Price')],
    cta_t='Adding pigmentation lasers to your clinic?', cta_p='Get a quote for the Pulse Pi-Code picosecond laser.')

# ================================================================ TRACHEOSTOMY (27 Sep)
TR = dict(file='blog-tracheostomy-procedure-indications-recovery.html', banner='Tracheostomy',
    date_iso='2026-09-27', date_txt='September 27, 2026', topic='Tracheostomy: Procedure, Indications and Recovery',
    title='Tracheostomy: Why It Is Done, Procedure and Recovery | Pulse',
    desc='Why a tracheostomy is done, when it replaces a breathing tube, open vs bedside percutaneous procedure, recovery, speaking and eating, risks and removal.',
    h1='Tracheostomy: Why It Is Done, the Procedure and Recovery',
    deck='Families usually hear the word tracheostomy in the ICU, often after a week on a ventilator. This guide follows the journey in order: why, when, how, the first weeks, and removal.',
    cat='Critical Care', cat_url='/critical-care.html', mid='Setting up an ICU?',
    snippet=('A <strong>tracheostomy</strong> is an opening made in the front of the neck into the windpipe, with a tube placed in it to help breathing. '
             'It is done in emergencies for a blocked upper airway, and more often as a planned step for patients who need a <strong>ventilator for more than about a week</strong>, cannot clear mucus, or have head and neck problems. '
             'It can be done as <strong>open surgery</strong> in the operating theatre or <strong>percutaneously at the ICU bedside</strong>. For most people it is temporary; full healing takes about two weeks. ' + BR_C),
    body=f'''  <h2 id="why">Why Is a Tracheostomy Done?</h2>
  {table(['Emergency reasons', 'Planned (elective) reasons'], [
        ['Sudden blockage of the upper airway &ndash; foreign body, severe allergic swelling, deep neck infection', 'Long-term ventilator support and help with weaning'],
        ['Serious injury to the voice box or severe facial fractures', 'Major head and neck surgery or swelling expected to block the airway'],
        ['Making an emergency neck airway (cricothyrotomy) permanent', 'Repeated aspiration, nerve and muscle disease with breathing failure, narrowing below the vocal cords, severe sleep apnea not helped otherwise'],
  ])}
  <p>From StatPearls (updated September 2025). Cleveland Clinic adds trouble clearing mucus by coughing and needing a ventilator for more than a week.</p>

  <h2 id="vs-et-tube">Breathing Tube in the Mouth vs Tracheostomy: Why Doctors Switch</h2>
  {table(['', 'Endotracheal (mouth) tube', 'Tracheostomy tube'], [
        ['Path', 'Through mouth and vocal cords', 'Directly through the neck into the windpipe'],
        ['Length and width', 'Longer and narrower', 'Shorter and wider, so breathing takes less effort'],
        ['Comfort and sedation', 'Usually needs more sedation', 'More comfortable; easier to reduce sedation'],
        ['Mucus clearance', 'Harder', 'Easier to suction'],
        ['Talking and eating', 'Not possible', 'Possible later with a speaking valve and swallowing therapy'],
  ])}
  <p>StatPearls says these advantages can help ventilator weaning. Timing is decided case by case: traditionally 5 to 7 days after intubation, with surgical trauma guidelines (EAST) recommending early placement within 3 to 7 days for severe head injury or expected long ventilation.</p>
<!--MID-->

  <h2 id="procedure">The Two Ways It Is Done</h2>
  {table(['', 'Open (surgical)', 'Percutaneous (bedside)'], [
        ['Where', 'Operating theatre, usually under general anaesthesia', 'ICU bedside (or theatre)'],
        ['Who', 'Surgeon with anaesthesia team', 'Usually an intensivist or chest physician; two trained doctors'],
        ['How', 'Small cut 1&ndash;2 cm below the cricoid; windpipe opened between the 2nd and 3rd rings', 'Needle and guidewire under bronchoscope view, then the opening is stretched with dilators'],
        ['Compared', '&mdash;', 'Shorter (about 20 vs 42 minutes in one trial), less blood loss and lower infection risk (StatPearls; Rashid and Islam 2017)'],
  ])}
  <p>The first tube change after open surgery is usually around day 5. Rashid and Islam (2017) note the bedside method needs extra care in very obese patients, patients with bleeding problems, and those needing high ventilator support or several blood-pressure drugs.</p>

  <h2 id="recovery">Recovery: The First Weeks</h2>
  <ul>
    <li><strong>Hospital stay:</strong> Cleveland Clinic says a few days to a few weeks, depending on the illness that led to it.</li>
    <li><strong>Healing:</strong> about two weeks on average. Neck soreness is common.</li>
    <li><strong>Speaking:</strong> after some healing, by covering the opening with a finger or using a speaking valve, with help from a speech therapist.</li>
    <li><strong>Eating:</strong> swallowing takes practice; some people need tube feeding at first.</li>
    <li><strong>Daily care:</strong> cleaning, suctioning and cuff checks; see {A('/blog-tracheostomy-tube-parts-types-care.html', 'tracheostomy tube parts and daily care')}.</li>
  </ul>

  <h2 id="risks">Risks, by When They Happen</h2>
  {table(['When', 'Possible problems (StatPearls)'], [
        ['During the procedure', 'Bleeding (most common), air leaking into the chest, rarely airway fire'],
        ['Early, first days', 'Mild infection, tube blockage by blood or mucus, tube slipping out or into a false passage'],
        ['Late, weeks to months', 'Narrowing of the windpipe from cuff pressure; rare (under 1%) abnormal openings into the food pipe or a large artery'],
  ])}
  <p>Keeping cuff pressure low, the tube clean and the right size lowers these risks.</p>

  <h2 id="removal">Removal (Decannulation)</h2>
  <p>For most people a tracheostomy is temporary. Once the airway problem has resolved, the tube is removed; this is called decannulation. StatPearls says most openings close within 24 to 48 hours, while Cleveland Clinic notes full closure can take a few weeks and a small procedure is sometimes needed. Most people are left with a small scar.</p>

  <h2 id="for-hospitals">For ICUs</h2>
  <p>Tracheostomy patients need a ventilator, monitoring, suction and emergency equipment at the bed. Pulse supplies the {VENT}, the {MON7} and the {CART}. See also {A('/blog-patient-on-ventilator.html', 'patient on ventilator')} and {A('/blog-suction-machine-uses-types-price.html', 'suction machine')}.</p>''',
    facts=['A tracheostomy is an opening in the front of the neck into the windpipe, with a tube placed to help breathing.',
           'Common planned reasons are long ventilator support, trouble clearing mucus and major head and neck surgery.',
           'It can be done by open surgery or percutaneously at the ICU bedside; the bedside method has shorter procedure time and less blood loss.',
           'For most people it is temporary; healing takes about two weeks and most openings close within days of removal.',
           EQ_C],
    faqs=[('What is a tracheostomy?', 'An opening made in the front of the neck into the windpipe, with a tube placed in it to help breathing.'),
          ('Why is a tracheostomy done?', 'For a blocked upper airway, long ventilator support, trouble clearing mucus, major head and neck surgery, or nerve and muscle disease affecting breathing.'),
          ('When is a tracheostomy done for ventilator patients?', 'Usually after about 5 to 7 days on a breathing tube, or within 3 to 7 days for severe head injury or expected long ventilation.'),
          ('What is the difference between a tracheostomy and a tracheotomy?', 'Tracheotomy is the operation that makes the opening; tracheostomy is the opening itself. The words are often used interchangeably.'),
          ('What is a percutaneous tracheostomy?', 'A tracheostomy done at the ICU bedside using a needle, guidewire and dilators under bronchoscope view, instead of open surgery.'),
          ('Is a tracheostomy permanent?', 'For most people it is temporary and the tube is removed once the airway problem resolves.'),
          ('How long does it take to recover from a tracheostomy?', 'About two weeks to heal on average. The hospital stay can be a few days to a few weeks.'),
          ('Can a person talk with a tracheostomy?', 'Yes, after some healing, by covering the opening or using a speaking valve, with help from a speech therapist.'),
          ('Can a person eat with a tracheostomy?', 'Yes, but swallowing takes practice. Some people need tube feeding at first.'),
          ('What are the risks of a tracheostomy?', 'Bleeding, infection, tube blockage or displacement, and later narrowing of the windpipe. Serious fistulas are rare.'),
          ('Why is a tracheostomy better than a mouth breathing tube for long ventilation?', 'It is shorter and wider, more comfortable, needs less sedation and makes suctioning easier, which can help weaning.'),
          ('What is decannulation?', 'Removal of the tracheostomy tube once it is no longer needed.'),
          ('How long does the tracheostomy hole take to close?', 'Most close within 24 to 48 hours after removal, though full closure can take a few weeks.'),
          ('Which equipment is needed for a tracheostomy patient in the ICU?', 'A ventilator, patient monitor, suction and emergency equipment. ' + EQ_C)],
    sources=[f'<a href="{SP_TR}" {S}>Tracheostomy</a> (StatPearls, editor Cecily F. Wang, updated 15 September 2025)',
             f'<a href="{CC_TR}" {S}>Tracheostomy</a> (Cleveland Clinic, reviewed 12 February 2025)',
             f'<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC5696543" {S}>Percutaneous tracheostomy: a comprehensive review</a> (Rashid and Islam, <em>Journal of Thoracic Disease</em>, September 2017)'],
    disclaimer=DISC_M,
    related=[rel('blog-tracheostomy-tube-parts-types-care.html', 'Tracheostomy Tube', 'Tracheostomy Tube: Parts and Care'),
             rel('blog-patient-on-ventilator.html', 'Patient on Ventilator', 'Patient on Ventilator'),
             rel('blog-ventilator-associated-pneumonia-vap.html', 'Ventilator-Associated Pneumonia', 'Ventilator-Associated Pneumonia'),
             rel('blog-ambu-bag-parts-uses-sizes.html', 'Ambu Bag', 'Ambu Bag: Parts and Use')],
    cta_t='Setting up an ICU?', cta_p='Get a quote for Pulse ICU ventilators, patient monitors and crash carts.')

GUIDES += [DI, LP, TR]
