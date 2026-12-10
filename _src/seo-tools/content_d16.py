LA_SP = 'https://www.statpearls.com/point-of-care/21427'
LA_FORTIS = 'https://www.fortishealthcare.com/blogs/when-standard-angioplasty-not-enough-excimer-laser-coronary-angioplasty-elca-complex-heart'
LA_MEDICOVER = 'https://www.medicoverhospitals.in/surgery-cost/angioplasty-cost'
LA_YASHODA = 'https://yashodahospitals.com/kolkata/procedure-cost/angioplasty'

DC_KIR = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8640568'
DC_CSN = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5332079'
DC_CREDI = 'https://credihealth.com/procedures/india/permacath-insertion-cost'

HM_STAR = 'https://www.starhealth.in/answers/what-is-the-average-cost-of-laser-hair-removal-treatment'
HM_MEDANTA = 'https://www.medanta.org/patient-education-blog/laser-hair-removal-how-it-works-benefits-side-effects-and-cost'
HM_JCAS = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6484575/'
HM_IJD = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2807715'

# ---------------------------------------------------------------- LASER ANGIOPLASTY
LAS = dict(file='blog-laser-angioplasty.html', banner='Laser Angioplasty',
    date_iso='2026-09-19', date_txt='September 19, 2026',
    topic='Laser Angioplasty',
    title='Laser Angioplasty: Procedure, Uses, Cost in India | Pulse',
    desc='What laser angioplasty (ELCA) is, when cardiologists use it, how it compares with balloon angioplasty, its risks, recovery and cost in India.',
    h1='Laser Angioplasty: How It Works, When It Is Used and Cost',
    deck='Laser angioplasty is not a replacement for a stent. It is a tool for tough blockages that a balloon cannot cross or open. Here is how it works, who needs it and what it costs in India.',
    cat='Cardiac Care', cat_url='/cardiac-care.html',
    mid='Stocking your cath lab?',
    snippet=('<strong>Laser angioplasty</strong>, or <strong>excimer laser coronary angioplasty (ELCA)</strong>, uses short pulses of 308 nm ultraviolet light, sent through a thin catheter, to break down hard plaque, clot or scar tissue inside a heart artery. '
             'It is used for <strong>difficult blockages</strong>, such as a blocked old stent or a lesion a balloon cannot cross, and is <strong>almost always followed by a balloon or stent</strong>. Indian hospitals list it at about <strong>Rs 2.5 to 5 lakh</strong>. This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies stents, PTCA balloons and cath lab devices.'),
    body=f'''  <h2 id="what-it-is">What Is Laser Angioplasty?</h2>
  <p>In a normal angioplasty, a balloon is pushed into the narrowed part of a heart artery and inflated, and a stent is usually left behind to keep it open. Some blockages are too hard, too tight or too long for this to work well. Laser angioplasty prepares these blockages first.</p>
  <p>The laser is a <strong>xenon chloride excimer laser</strong>. According to StatPearls (updated July 2023), it gives off pulsed ultraviolet light at <strong>308 nm</strong>. The light reaches only <strong>0 to 30 micrometres</strong> into tissue, which limits damage to the artery wall. It breaks plaque into tiny particles, usually under 10 micrometres, which the body clears on its own.</p>
  <p>Fortis Hospital Mohali&rsquo;s cardiology head describes it as a <strong>lesion-preparation step</strong>: it &ldquo;does not replace standard angioplasty&rdquo;. In most cases a stent is still placed afterwards, though a drug-coated balloon may be used in selected patients.</p>

  <h2 id="when-used">When Do Cardiologists Use It?</h2>
  <p>Most blockages never need a laser. StatPearls lists these FDA-approved uses:</p>
  {table(['Problem', 'Why a laser helps'], [
        ['Blockage a balloon cannot cross or open', 'The laser makes a channel so a balloon can follow'],
        ['Blocked old stent (in-stent restenosis)', 'Removes tissue that has grown inside the stent'],
        ['Chronic total occlusion (CTO)', 'Softens the hard cap at the start of the blockage'],
        ['Moderately calcified lesions', 'Breaks up hard plaque before ballooning'],
        ['Long lesions (over 20 mm)', 'Debulks plaque along the length'],
        ['Ostial and eccentric lesions', 'Treats awkward blockages at a branch opening or on one side'],
        ['Clot in an old bypass graft', 'Breaks down clot and graft plaque'],
  ])}
  <p>The Fortis article adds under-expanded stents and heavy clot, including some heart attacks, as other uses.</p>
<!--MID-->

  <h2 id="vs-balloon">Laser Angioplasty vs Balloon Angioplasty vs Stent</h2>
  {table(['', 'Balloon angioplasty', 'Stent', 'Laser angioplasty'], [
        ['What it does', 'Stretches the narrowed artery', 'Holds the artery open', 'Breaks down plaque or clot'],
        ['Used for', 'Most blockages', 'Most blockages, after the balloon', 'Hard, tight or blocked-stent cases'],
        ['Used alone?', 'Sometimes', 'Placed after the balloon', 'Rarely; a balloon or stent follows'],
        ['Availability', 'Every cath lab', 'Every cath lab', 'Selected centres'],
  ])}
  <p>New to these terms? See {A('/blog-angiogram-vs-angioplasty.html', 'angiogram vs angioplasty')} and {A('/blog-ptca-full-form-procedure.html', 'what PTCA means')}.</p>

  <h2 id="procedure">How the Procedure Is Done</h2>
  <ol>
    <li>A small puncture is made in the wrist or groin under local anaesthesia, as for any angioplasty.</li>
    <li>A thin guidewire (0.014 inch) is passed across the blockage.</li>
    <li>The laser catheter slides over the same wire. StatPearls lists sizes of 0.9, 1.4, 1.7 and 2.0 mm; the 0.9 mm catheter is used most.</li>
    <li>The artery is flushed with saline, because blood and contrast dye absorb laser light and can cause gas bubbles.</li>
    <li>The laser fires in bursts of 5 to 10 seconds, with 5 to 10 second rests, while the catheter moves forward slowly, under 1 mm a second.</li>
    <li>A balloon is then inflated and, in most cases, a stent or drug-coated balloon is used.</li>
  </ol>
  <p>The Fortis article says the procedure is not painful, though a brief warm feeling is possible when the laser fires. Staff and patient wear tinted goggles during lasing.</p>

  <h2 id="results">How Well Does It Work?</h2>
  <p>The Fortis article (August 2026) summarises the main studies:</p>
  {table(['Study', 'Patients or lesions', 'Success'], [
        ['LARS', '440 patients with blocked or narrowed stents', '91% procedural success'],
        ['LAVA registry', 'Mostly balloon-uncrossable lesions', '90.0% technical, 88.8% procedural success'],
        ['Uncrossable-lesion registry', '126 lesions', '81.8% success; heavy calcium predicted failure'],
        ['LEONARDO', 'Complex calcified, balloon-resistant lesions', '93.7% laser success'],
  ])}
  <p>The same article notes that blocked stents can narrow again after laser treatment, so ongoing medicines and follow-up still matter.</p>

  <h2 id="risks">Risks and Complications</h2>
  <p>In the LARS study, as reported by Fortis:</p>
  <ul>
    <li><strong>Perforation</strong> (a tear through the artery wall): 0.9%.</li>
    <li><strong>Dissection</strong> after the laser: 4.8%, compared with 9.3% after the balloon in the same study.</li>
    <li><strong>Heart attack (Q-wave MI)</strong>: 0.5%; <strong>tamponade</strong> (fluid around the heart): 0.5%.</li>
  </ul>
  <p>StatPearls notes that perforation risk rises when the wrong catheter is used, too much force is applied, or the laser runs too long at high settings. Relative reasons to avoid it include a sharp bend in the artery (over 45 degrees), an existing tear, and an unprotected left main artery.</p>

  <h2 id="cost">Laser Angioplasty Cost in India</h2>
  {table(['Hospital listing', 'Laser angioplasty price'], [
        ['Medicover Hospitals (2026 cost page)', 'Rs 3,00,000 to 5,00,000'],
        ['Yashoda Hospitals, Kolkata', 'About Rs 2,50,000'],
  ])}
  <p>For comparison, Medicover lists drug-eluting stent angioplasty at Rs 2.5 to 4.5 lakh. The laser adds the cost of a single-use laser catheter on top of the usual balloon and stent. Final bills depend on the number of stents, hospital stay and city. See {A('/blog-angioplasty-cost-india.html', 'angioplasty cost in India')} and {A('/blog-stent-price-india.html', 'stent price in India')}.</p>

  <h2 id="recovery">Recovery After Laser Angioplasty</h2>
  <ul>
    <li>Most stable patients go home the next day, according to the Fortis article.</li>
    <li>Normal activities usually resume within a few days.</li>
    <li>Blood thinners (dual antiplatelet therapy), statins and blood pressure and sugar control are still needed.</li>
  </ul>
  <p>Follow your cardiologist&rsquo;s plan for medicines and check-ups. See {A('/blog-recovery-after-angioplasty-stent.html', 'recovery after angioplasty')}.</p>

  <h2 id="questions">Questions to Ask Your Cardiologist</h2>
  <ul>
    <li>Why does my blockage need a laser rather than a balloon alone?</li>
    <li>Are other options possible, such as rotablation, IVL or a cutting balloon?</li>
    <li>Will I get a stent or a drug-coated balloon afterwards?</li>
    <li>What does the package price include?</li>
  </ul>

  <h2 id="for-cath-labs">For Cath Labs</h2>
  <p>A laser opens the way, but the balloon and stent finish the job. Pulse supplies the {A('/cardiac-care/glider-ptca-balloon/', 'Glider PTCA balloon')} in semi-compliant, non-compliant and CTO versions (CTO sizes from 1.00 mm), the {A('/cardiac-care/mamba-drug-coated-balloon/', 'Mamba sirolimus drug-coated balloon')} for in-stent restenosis cases where a new stent is not wanted, and drug-eluting stents. See {A('/blog-drug-coated-balloon-vs-stent.html', 'drug-coated balloon vs stent')} and {A('/blog-ptca-balloon-price-india.html', 'PTCA balloon price')}.</p>''',
    facts=[
        'Laser angioplasty (ELCA) uses 308 nm pulsed ultraviolet light to break down plaque, clot and scar tissue.',
        'It is a lesion-preparation step; a balloon or stent almost always follows.',
        'FDA-approved uses include balloon-uncrossable lesions, in-stent restenosis and chronic total occlusions.',
        'In the LARS study of 440 patients with blocked stents, procedural success was 91% and perforation 0.9%.',
        'Indian hospitals list laser angioplasty at about Rs 2.5 lakh to Rs 5 lakh.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies PTCA balloons, drug-coated balloons and drug-eluting stents.',
    ],
    faqs=[
        ('What is laser angioplasty?', 'A procedure that uses short pulses of 308 nm ultraviolet laser light, sent through a thin catheter, to break down hard plaque, clot or scar tissue in a heart artery before a balloon or stent is used.'),
        ('What is the cost of laser angioplasty in India?', 'Indian hospital cost pages list it at about Rs 2.5 lakh (Yashoda, Kolkata) to Rs 3 to 5 lakh (Medicover). The final bill depends on stents, hospital stay and city.'),
        ('Is laser angioplasty better than balloon angioplasty?', 'Not for most blockages. It is used for difficult cases, such as a blocked old stent or a blockage a balloon cannot cross, and is usually followed by a balloon or stent.'),
        ('Does laser angioplasty need a stent?', 'In most cases, yes. The laser prepares the blockage, and a stent or, in selected cases, a drug-coated balloon is used afterwards.'),
        ('Is laser angioplasty painful?', 'It is done under local anaesthesia through the wrist or groin. A brief warm feeling is possible when the laser fires.'),
        ('What is ELCA?', 'Excimer laser coronary angioplasty, also called excimer laser coronary atherectomy. It is the medical name for laser angioplasty of the heart arteries.'),
        ('When is laser angioplasty used?', 'For balloon-uncrossable lesions, blocked old stents, chronic total occlusions, long or calcified lesions, ostial lesions and clot in old bypass grafts.'),
        ('What are the risks of laser angioplasty?', 'In the LARS study, perforation was 0.9%, dissection after the laser 4.8%, heart attack 0.5% and tamponade 0.5%.'),
        ('How long is the hospital stay after laser angioplasty?', 'Most stable patients go home the next day, and normal activities usually resume within a few days.'),
        ('Can laser angioplasty avoid bypass surgery?', 'In selected patients with difficult blockages, it can make angioplasty possible. Whether bypass is still better is a decision for the heart team.'),
        ('Is laser angioplasty available in India?', 'Yes, at selected heart centres with an excimer laser, such as Fortis Hospital Mohali. Ask your cardiologist which centres near you offer it.'),
        ('What wavelength does laser angioplasty use?', 'The excimer laser used for heart arteries works at 308 nm, in the ultraviolet range.'),
        ('Why is saline used during laser angioplasty?', 'Blood and contrast dye absorb laser energy and can form gas bubbles, which raises the risk of tears. Saline gives a clear path for the laser.'),
        ('Which balloons and stents are used after laser angioplasty?', 'Usually a non-compliant balloon, then a drug-eluting stent or a drug-coated balloon. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies PTCA balloons, drug-coated balloons and drug-eluting stents.'),
    ],
    sources=[
        f'<a href="{LA_SP}" {S}>Excimer Laser Coronary Angioplasty</a> (StatPearls, updated 24 July 2023)',
        f'<a href="{LA_FORTIS}" {S}>When Standard Angioplasty Is Not Enough: ELCA for Complex Heart Blockages</a> (Fortis Hospital Mohali, 13 August 2026)',
        f'<a href="{LA_MEDICOVER}" {S}>Angioplasty Cost in India</a> (Medicover Hospitals, 2026)',
        f'<a href="{LA_YASHODA}" {S}>Angioplasty Surgery Cost in Kolkata</a> (Yashoda Hospitals, 2026)',
    ],
    disclaimer='Prices are hospital-published ranges and change often. This guide is general information, not medical advice; treatment decisions are made by your cardiologist.',
    related=[
        rel('blog-angiogram-vs-angioplasty.html', 'Angiogram vs Angioplasty', 'Angiogram vs Angioplasty'),
        rel('blog-angioplasty-cost-india.html', 'Angioplasty Cost in India', 'Angioplasty Cost in India'),
        rel('blog-drug-coated-balloon-vs-stent.html', 'Drug-Coated Balloon vs Stent', 'Drug-Coated Balloon vs Stent'),
        rel('blog-recovery-after-angioplasty-stent.html', 'Angioplasty Recovery', 'Recovery After Angioplasty'),
    ],
    cta_t='Stocking your cath lab?',
    cta_p='Get a quote for Pulse PTCA balloons, drug-coated balloons and stents.',
)

# ---------------------------------------------------------------- TYPES OF DIALYSIS CATHETER
DCT = dict(file='blog-types-of-dialysis-catheter.html', banner='Types of Dialysis Catheter',
    date_iso='2026-07-08', date_txt='July 8, 2026',
    topic='Types of Dialysis Catheter',
    title='Types of Dialysis Catheter: Temporary vs Permcath | Pulse',
    desc='Temporary vs permanent (tunnelled) dialysis catheters: neck, chest and femoral sites, sizes and lengths, how long each lasts, infection risk and cost.',
    h1='Types of Dialysis Catheter: Temporary, Permanent, Sites and Sizes',
    deck='A dialysis catheter is a soft tube placed in a large vein so blood can flow to the dialysis machine. Here is how temporary and permanent (perm) catheters differ, where they go, and how long each can stay.',
    cat='Renal Care', cat_url='/renal-care.html',
    mid='Stocking your dialysis unit?',
    snippet=('There are two main <strong>types of dialysis catheter</strong>: <strong>temporary (non-tunnelled)</strong> catheters, placed directly into a vein for emergency or short-term dialysis, and <strong>permanent or &ldquo;perm&rdquo; (tunnelled, cuffed)</strong> catheters, which run under the skin to a cuff and can stay for months. '
             'The <strong>right internal jugular vein in the neck</strong> is the preferred site for both. Tunnelled catheters have about a third of the bloodstream infection rate (1.6 vs 4.8 per 1,000 catheter days). This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies haemodialysis machines, dialysers and dialysis consumables.'),
    body=f'''  <h2 id="at-a-glance">Dialysis Catheter Types at a Glance</h2>
  {table(['', 'Temporary (non-tunnelled)', 'Permanent / permcath (tunnelled, cuffed)'], [
        ['How it is placed', 'Straight through the skin into the vein', 'Under the skin through a short tunnel, then into the vein'],
        ['Cuff', 'No', 'Yes, a felt cuff that the tissue grows into'],
        ['Meant for', 'Emergency or short-term dialysis', 'Weeks to months, while a fistula matures'],
        ['Usual time limit', 'Up to about 1 week (KDOQI definition)', 'Long term; cuff anchors in 4 to 6 weeks'],
        ['Bloodstream infection', '4.8 per 1,000 catheter days', '1.6 per 1,000 catheter days'],
        ['Common sites', 'Right neck, then groin', 'Right neck, then left neck'],
  ])}
  <p>Infection figures are from the Maki review, as quoted in Kidney International Reports (2021). A catheter is always a bridge: for long-term dialysis, an AV fistula is the goal. See {A('/blog-av-fistula-vs-catheter-dialysis.html', 'AV fistula vs catheter')}.</p>

  <h2 id="temporary">Temporary (Non-Tunnelled) Dialysis Catheter</h2>
  <p>This is the catheter used when dialysis is needed urgently, for example in sudden kidney failure or when a patient arrives very unwell. It goes straight through the skin into a large vein, usually at the bedside with ultrasound guidance.</p>
  <ul>
    <li>Kidney International Reports (Sohail and colleagues, 2021) describes it as short-term access, up to about 1 week.</li>
    <li>The Canadian Society of Nephrology review (2016) notes that this 1-week limit fits chronic patients better than patients with sudden kidney injury, whose dialysis length is uncertain. In two large trials, dialysis for sudden kidney injury lasted 12 to 13 days on average.</li>
    <li>It is usually a double-lumen (two-channel) tube: one channel takes blood to the machine, the other returns it.</li>
  </ul>
<!--MID-->

  <h2 id="permanent">Permanent (Tunnelled) Catheter: What Is a Permcath?</h2>
  <p>A <strong>permcath</strong> (often written &ldquo;perm cath&rdquo; or &ldquo;permacath&rdquo;) is a tunnelled, cuffed catheter. It enters the skin on the upper chest, runs a short way under the skin, then enters the vein in the neck. A small felt cuff sits in the tunnel; tissue grows into it over 4 to 6 weeks, which holds the catheter in place and blocks germs from tracking in.</p>
  <ul>
    <li>Used when dialysis will last weeks or months, for example while an AV fistula matures.</li>
    <li>Usually placed by a nephrologist, radiologist or surgeon, often with X-ray guidance.</li>
    <li>Removal after more than about 3 weeks may need a small cut to free the cuff (Canadian Society of Nephrology review).</li>
  </ul>
  <p>Kidney International Reports suggests a tunnelled catheter may be the better first choice even in the ICU, because there is no reliable way to predict kidney recovery within a week.</p>

  <h2 id="sites">Catheter Sites: Neck, Chest and Groin</h2>
  {table(['Site', 'Temporary catheter', 'Tunnelled catheter', 'Notes'], [
        ['Right internal jugular (neck)', '1st choice', '1st choice', 'Straight path to the heart, fewest problems'],
        ['Femoral (groin)', '2nd choice', 'Only if neck veins are blocked', 'Easy in emergencies; higher colonisation in heavier patients'],
        ['Left internal jugular (neck)', '3rd choice', '2nd choice', 'Longer, curved path'],
        ['Subclavian (under the collarbone)', 'Last choice', 'Avoided', 'About 4 times the risk of vein narrowing'],
  ])}
  <p>Site order is from the Canadian Society of Nephrology review (2016); the subclavian risk is from Kidney International Reports (2021). Ideally, a catheter goes on the opposite side to a planned or maturing fistula.</p>
  <p>The same 2021 review reports that left neck catheters had about twice the infection rate (0.50 vs 0.27 per 100 catheter days) and over twice the dysfunction rate of right neck catheters. In people with a BMI over 28.4, groin catheters had about double the colonisation of neck catheters.</p>

  <h2 id="sizes">Dialysis Catheter Sizes and Lengths</h2>
  {table(['Catheter and site', 'Typical length'], [
        ['Temporary, right neck', 'About 15 cm'],
        ['Temporary, groin', '15 to 20 cm often reaches only the iliac vein; longer works better'],
        ['Tunnelled, right neck', '19 to 31 cm'],
        ['Tunnelled, left neck', '23 to 36 cm'],
        ['Tunnelled, groin', 'Typically 33 to 45 cm'],
  ])}
  <p>Lengths are from Kidney International Reports (2021), Table 1. The right length matters because the tip must sit in the right place for good flow: near where the large vein meets the heart for a temporary neck catheter, and in the upper right atrium for a tunnelled one. For reference, Pulse&rsquo;s own temporary double-lumen catheters are 11.5 and 12 Fr (4 mm across).</p>

  <h2 id="tip-designs">Tip Designs</h2>
  <p>Tunnelled catheters come with step tips, split tips or symmetric tips, and some units use two separate single catheters. A meta-analysis quoted in the 2021 review found <strong>no difference in long-term function</strong> between step, split and symmetric tips, so the choice is usually the operator&rsquo;s preference.</p>

  <h2 id="infection">Infection Prevention</h2>
  <p>Infection is the biggest catheter risk. Points from the 2021 review:</p>
  <ul>
    <li>Chlorhexidine skin cleaning halves bloodstream infection compared with water-based povidone-iodine (relative risk 0.51).</li>
    <li>A &ldquo;scrub-the-hub&rdquo; routine cut infections by 65% in one observational study.</li>
    <li>Citrate locks had lower infection than heparin locks (1.1 vs 4.1 per 1,000 catheter days).</li>
  </ul>
  <p>See {A('/blog-dialysis-catheter-care-infection-prevention.html', 'dialysis catheter care')} for daily care at home and in the unit.</p>

  <h2 id="cost">Permcath Insertion Cost in India</h2>
  <p>Credihealth lists permacath insertion in India at about <strong>Rs 50,000 to Rs 1,50,000</strong>, depending on the hospital and city. Temporary catheters cost much less. For catheter prices themselves, see {A('/blog-hemodialysis-catheter-price-india.html', 'hemodialysis catheter price in India')}.</p>

  <h2 id="questions">Questions to Ask the Dialysis Team</h2>
  <ul>
    <li>Is a temporary or a tunnelled catheter better for me, and for how long?</li>
    <li>Which side and vein will you use, and why?</li>
    <li>When should we plan the AV fistula, and on which arm?</li>
    <li>How do I keep the dressing dry, and what signs of infection should I watch for?</li>
  </ul>

  <h2 id="for-units">For Dialysis Units</h2>
  <p>Pulse supplies the {A('/renal-care/pd-cath/', 'PD-Cath temporary haemodialysis catheter')} in single (8 Fr), double (11.5 and 12 Fr) and triple-lumen (12 Fr) versions, in 13, 16 and 20 cm lengths. It is made of biocompatible PU, radiopaque and MRI compatible, and comes as a kit with guidewire, dilator and needle. Pulse does not make tunnelled (perm) catheters. For long-term access, see {A('/blog-types-of-av-fistula.html', 'types of AV fistula')}.</p>''',
    facts=[
        'Dialysis catheters are temporary (non-tunnelled) or permanent (tunnelled, cuffed).',
        'Temporary catheters are meant for short-term use, up to about 1 week; tunnelled ones for weeks to months.',
        'Tunnelled catheters had 1.6 vs 4.8 bloodstream infections per 1,000 catheter days for non-tunnelled ones.',
        'The right internal jugular vein is the first choice for both types.',
        'Tunnelled right neck catheters are typically 19 to 31 cm long; temporary right neck ones about 15 cm.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies PD-Cath temporary catheters in 8 to 12 Fr, 13 to 20 cm.',
    ],
    faqs=[
        ('What are the types of dialysis catheter?', 'Two main types: temporary (non-tunnelled) catheters for emergency or short-term dialysis, and permanent or perm (tunnelled, cuffed) catheters for weeks to months.'),
        ('What is a permanent catheter for dialysis?', 'A tunnelled, cuffed catheter that runs under the skin of the chest before entering a neck vein. Tissue grows into its cuff, which holds it in place and lowers infection.'),
        ('What is a permcath?', 'A permcath is the common name for a tunnelled, cuffed haemodialysis catheter. It is used when dialysis will last weeks or months, often while an AV fistula matures.'),
        ('What is the difference between a temporary and a permanent dialysis catheter?', 'A temporary catheter goes straight into the vein and is meant for about a week. A permanent catheter is tunnelled under the skin with a cuff and can stay for months, with lower infection risk.'),
        ('Where is a dialysis catheter inserted?', 'Most often in the right internal jugular vein in the neck. The groin (femoral) vein and the left neck vein are other options; the vein under the collarbone is avoided.'),
        ('How long can a temporary dialysis catheter stay?', 'It is meant for short-term use, up to about 1 week, though patients with sudden kidney injury sometimes need it longer.'),
        ('How long can a permcath stay?', 'Months, if it works well and stays free of infection. The cuff anchors in 4 to 6 weeks, and the catheter is removed once a fistula is ready.'),
        ('What is a femoral catheter for dialysis?', 'A catheter placed in the large vein in the groin. It is quick to place in emergencies, but neck catheters are usually preferred.'),
        ('What is a dialysis neck catheter?', 'A catheter placed in the internal jugular vein in the neck. The right side is the preferred site for both temporary and permanent catheters.'),
        ('What size is a dialysis catheter?', 'A temporary right neck catheter is about 15 cm long, and tunnelled right neck catheters are 19 to 31 cm. Width is given in French (Fr) sizes; Pulse PD-Cath double-lumen catheters are 11.5 and 12 Fr.'),
        ('Is dialysis catheter insertion painful?', 'It is done under local anaesthetic to numb the area. We suggest asking the team what pain relief to use afterwards.'),
        ('What is the cost of permcath insertion in India?', 'Credihealth lists permacath insertion at about Rs 50,000 to Rs 1,50,000, depending on the hospital and city.'),
        ('Which is better, a dialysis catheter or an AV fistula?', 'An AV fistula is better for long-term dialysis, with fewer infections. A catheter is a bridge until a fistula or graft is ready.'),
        ('Which company makes dialysis catheters in India?', 'Several companies do. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies PD-Cath temporary haemodialysis catheters in single, double and triple-lumen versions.'),
    ],
    sources=[
        f'<a href="{DC_KIR}" {S}>Central Venous Catheters for Hemodialysis: the Myth and the Evidence</a> (Kidney International Reports, 11 October 2021)',
        f'<a href="{DC_CSN}" {S}>Practical Aspects of Nontunneled and Tunneled Hemodialysis Catheters</a> (Canadian Journal of Kidney Health and Disease, 27 September 2016)',
        f'<a href="{DC_CREDI}" {S}>Permacath Insertion Cost in India</a> (Credihealth, 2026)',
    ],
    disclaimer='This guide is general information, not medical advice. The type and site of a dialysis catheter are decided by your nephrologist.',
    related=[
        rel('blog-av-fistula-vs-catheter-dialysis.html', 'AV Fistula vs Catheter', 'AV Fistula vs Catheter'),
        rel('blog-dialysis-catheter-care-infection-prevention.html', 'Dialysis Catheter Care', 'Dialysis Catheter Care'),
        rel('blog-hemodialysis-catheter-price-india.html', 'Hemodialysis Catheter Price Guide', 'Hemodialysis Catheter Price'),
        rel('blog-types-of-av-fistula.html', 'Types of AV Fistula', 'Types of AV Fistula'),
    ],
    cta_t='Stocking your dialysis unit?',
    cta_p='Get a quote for Pulse PD-Cath catheters, dialysers and blood tubing.',
)

# ---------------------------------------------------------------- LASER HAIR REMOVAL FOR MEN
LHM = dict(file='blog-laser-hair-removal-for-men.html', banner='Laser Hair Removal for Men',
    date_iso='2026-09-08', date_txt='September 8, 2026',
    topic='Laser Hair Removal for Men',
    title='Laser Hair Removal for Men: Cost, Beard, Back | Pulse',
    desc='Laser hair removal for men in India: chest, back and beard shaping costs, sessions needed, razor bumps, which laser suits Indian skin, and side effects.',
    h1='Laser Hair Removal for Men: Chest, Back, Beard, Cost and Sessions',
    deck='More men in India now use laser for the back, chest, shoulders and beard line. Thick, dark hair responds well, but larger areas cost more. Here is what to expect.',
    cat='Aesthetics', cat_url='/aesthetics.html',
    mid='Adding men&rsquo;s laser packages to your clinic?',
    snippet=('<strong>Laser hair removal for men</strong> works well because male hair is usually thick and dark, which absorbs laser energy. Common areas are the <strong>back, chest, shoulders, stomach and beard line</strong>. '
             'In India, a chest or back session costs about <strong>Rs 6,000 to Rs 10,000</strong>, and most people need <strong>6 to 8 sessions</strong>, plus one or two top-ups a year. For brown and dark skin, the <strong>1064 nm Nd:YAG</strong> laser is the safest choice. This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer that supplies aesthetic lasers and skin treatment machines.'),
    body=f'''  <h2 id="why-men">Why Men Choose Laser</h2>
  <ul>
    <li><strong>Less shaving and waxing</strong> on large areas such as the back and chest.</li>
    <li><strong>A cleaner beard line</strong> on the cheeks and neck.</li>
    <li><strong>Fewer razor bumps</strong> (ingrown hairs) on the neck and jaw.</li>
    <li><strong>Sport and fitness:</strong> swimmers, cyclists and gym-goers often treat the chest, back or legs.</li>
  </ul>
  <p>Medanta&rsquo;s August 2026 guide notes that the stomach, chest and shoulders are commonly treated in men alongside the back. The only area that cannot be treated is the eyelid, because it is too close to the eye.</p>

  <h2 id="cost">Laser Hair Removal for Men: Cost in India</h2>
  {table(['Area', 'Price per session'], [
        ['Chest or back (men)', 'Rs 6,000 to 10,000'],
        ['Full legs', 'Rs 7,000 to 12,000'],
        ['Lower or upper half legs', 'Rs 4,000 to 7,000'],
        ['Full body', 'Rs 15,000 to 25,000'],
  ])}
  <p>Source: Star Health (2026), which puts a full course at Rs 15,000 to Rs 80,000 depending on the area. Larger areas cost more because they take longer and need more laser energy. Package deals for 6 or more sessions usually lower the price per session. For more prices, see {A('/blog-laser-hair-removal-cost-india.html', 'laser hair removal cost in India')}.</p>
<!--MID-->

  <h2 id="sessions">How Many Sessions Do Men Need?</h2>
  <p>Medanta&rsquo;s guide says <strong>6 to 8 sessions</strong> usually achieve most of the hair reduction. Thinning is often visible after 2 to 3 sessions and clearer after 4 to 5. Most people then need <strong>1 or 2 maintenance sessions a year</strong> for minor regrowth.</p>
  <p>Men may need the upper end of this range, or more, for dense areas such as the back and beard line. Hair on the face and neck is often driven by hormones, so we suggest expecting slower results there than on the chest or legs.</p>

  <h2 id="beard">Beard Shaping and the Neck Line</h2>
  <p>Laser is not usually used to remove a whole beard. Men more often use it to:</p>
  <ul>
    <li>Clean up the upper cheeks, so the beard has a sharp line.</li>
    <li>Clear the neck below the jaw.</li>
    <li>Remove hair between the eyebrows or on the ears and nose tip.</li>
  </ul>
  <p>Because laser reduction is long-lasting, we suggest drawing the beard line together with the clinician before the first session. Once removed, hair in that area may not come back.</p>

  <h2 id="razor-bumps">Laser for Razor Bumps (Pseudofolliculitis Barbae)</h2>
  <p>Razor bumps happen when shaved, curly hairs grow back into the skin. A 2019 review in the Journal of Cutaneous and Aesthetic Surgery (Aleem and Majid, Srinagar) found laser hair removal gave over 50% improvement in long-standing cases. Results from studies in the review:</p>
  {table(['Study', 'Laser', 'Result'], [
        ['Leheta (Indian Journal of Dermatology, 2009)', 'Alexandrite vs IPL, split face, 15 men', 'About 80% improvement with Alexandrite in about 7 sessions vs 50% with IPL in 10 to 12'],
        ['Schulze et al.', 'Low-fluence 1064 nm Nd:YAG, skin types IV to VI', '91.2% mean reduction in bumps'],
        ['Weaver et al.', 'Long-pulse Nd:YAG, skin types V and VI', '75.92% fewer lesions'],
  ])}
  <p>In the Leheta trial, the laser side needed a top-up about every 6 months over a year, compared with about every 3 months on the IPL side. Side effects across the studies were mostly brief redness and swelling, with occasional crusts.</p>

  <h2 id="which-laser">Which Laser Suits Indian Men&rsquo;s Skin?</h2>
  {table(['Laser', 'Best for'], [
        ['Nd:YAG (1064 nm)', 'Brown and dark skin (types V and VI), deep coarse hair'],
        ['Diode (around 808 nm)', 'Most Indian skin types, at the right settings'],
        ['Alexandrite (755 nm)', 'Lighter skin with dark hair'],
        ['IPL', 'Lighter skin; usually needs more sessions'],
  ])}
  <p>Medanta&rsquo;s guide states that Fitzpatrick skin types V and VI need the Nd:YAG 1064 nm laser. Laser does not work well on grey, white or red hair, because there is little pigment to absorb the light. See {A('/blog-laser-hair-removal-machine-indian-skin.html', 'the best laser for Indian skin')}.</p>

  <h2 id="side-effects">Side Effects</h2>
  <ul>
    <li><strong>Redness and swelling:</strong> common, and usually settle within 24 hours (Medanta).</li>
    <li><strong>Dark or light patches:</strong> the main risk on brown skin, usually temporary.</li>
    <li><strong>Burns and scarring:</strong> uncommon with the right machine and settings.</li>
    <li><strong>Paradoxical hair growth:</strong> rarely, hair grows thicker near treated areas, especially on the face and neck. Tell your clinician if you notice it.</li>
  </ul>
  <p>See {A('/blog-laser-hair-removal-side-effects.html', 'laser hair removal side effects')} for what is normal and what is not.</p>

  <h2 id="prep">How to Prepare</h2>
  <ul>
    <li>Avoid sun, tanning and self-tan for 4 weeks before (Medanta).</li>
    <li>Shave the area the day before. Do not wax, thread or use hair removal creams.</li>
    <li>Ask about numbing cream for sensitive areas.</li>
    <li>After each session, use a cool compress and SPF 30 or higher, and avoid hot showers, steam and heavy exercise for 24 to 48 hours.</li>
  </ul>

  <h2 id="back-tips">Tips for Back and Chest Treatment</h2>
  <p>We suggest asking a friend or the clinic to shave hard-to-reach parts of the back, as patches of missed hair can cause discomfort. Gym-goers should plan sessions on rest days, since sweat and heat can irritate freshly treated skin.</p>

  <h2 id="for-clinics">For Clinics</h2>
  <p>Men&rsquo;s packages for the back and chest are large-area treatments, so speed and skin safety matter. The {A('/aesthetics/wavelength-pro-x/', 'Pulse Wavelength Pro X diode laser')} combines 755, 808, 940 and 1064 nm wavelengths in one machine, with a large 12 &times; 28 mm spot and continuous cooling, for skin types I to VI. See {A('/blog-laser-hair-removal-machine-price-india.html', 'laser hair removal machine price')}.</p>''',
    facts=[
        'Common areas for men are the back, chest, shoulders, stomach and beard line.',
        'A chest or back session costs about Rs 6,000 to Rs 10,000 in India (Star Health, 2026).',
        'Most people need 6 to 8 sessions, then 1 or 2 maintenance sessions a year.',
        'In a 2009 split-face trial, Alexandrite laser gave about 80% improvement in razor bumps vs 50% with IPL.',
        'For skin types V and VI, the 1064 nm Nd:YAG laser is the safest choice.',
        'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies the Wavelength Pro X 4-wavelength diode laser.',
    ],
    faqs=[
        ('Does laser hair removal work for men?', 'Yes. Men usually have thick, dark hair, which absorbs laser energy well. Common areas are the back, chest, shoulders, stomach and beard line.'),
        ('What is the cost of laser hair removal for men in India?', 'A chest or back session costs about Rs 6,000 to Rs 10,000, and a full-body session Rs 15,000 to Rs 25,000, according to Star Health (2026).'),
        ('How many sessions of laser hair removal do men need?', 'Usually 6 to 8 sessions, with 1 or 2 maintenance sessions a year. Dense areas such as the back and beard line may need more.'),
        ('Is laser hair removal permanent for men?', 'It gives long-lasting reduction, not complete removal. Some fine regrowth is common, which top-up sessions handle.'),
        ('Can men use laser for beard shaping?', 'Yes. Men often use it to clean up the upper cheeks and neck. Since the result is long-lasting, plan the beard line carefully before starting.'),
        ('Does laser help razor bumps?', 'Yes. A 2019 review found over 50% improvement in long-standing razor bumps, and some studies reported 75 to 91% fewer bumps.'),
        ('Which laser is best for Indian men?', 'For brown and dark skin, the 1064 nm Nd:YAG laser is the safest. Diode lasers also work for most Indian skin types at the right settings.'),
        ('Is back laser hair removal painful?', 'It can sting. Numbing cream can be applied 30 to 60 minutes before sensitive areas, and machines with skin cooling make it easier.'),
        ('What are the side effects of laser hair removal for men?', 'Redness and swelling for about a day, temporary dark or light patches on brown skin, and, rarely, burns or paradoxical hair growth.'),
        ('Can laser remove grey beard hair?', 'Usually not. Grey, white and red hair have too little pigment to absorb the laser.'),
        ('Should men shave before laser hair removal?', 'Yes. Shave the area the day before each session. Do not wax, thread or use hair removal creams.'),
        ('How long does a back laser session take?', 'Larger areas take longer than the face or underarms. Machines with a large spot size can treat a back faster.'),
        ('How long after laser can men go to the gym?', 'We suggest avoiding heavy exercise, steam and hot showers for 24 to 48 hours after each session.'),
        ('Which machines do clinics use for men&rsquo;s laser hair removal?', 'Diode and Nd:YAG lasers. Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies the Wavelength Pro X, which combines 755, 808, 940 and 1064 nm in one machine.'),
    ],
    sources=[
        f'<a href="{HM_STAR}" {S}>Average cost of laser hair removal treatment</a> (Star Health, 2026)',
        f'<a href="{HM_MEDANTA}" {S}>Laser Hair Removal: How It Works, Benefits, Side Effects and Cost</a> (Medanta, 27 August 2026, reviewed by a dermatologist)',
        f'<a href="{HM_JCAS}" {S}>Unconventional Uses of Laser Hair Removal: A Review</a> (Journal of Cutaneous and Aesthetic Surgery, January 2019)',
        f'<a href="{HM_IJD}" {S}>Long Pulse Alexandrite Laser vs IPL for Pseudofolliculitis Barbae, One-Year Follow-Up</a> (Indian Journal of Dermatology, October 2009)',
    ],
    disclaimer='Prices are published ranges and change often. This guide is general information, not medical advice; see a dermatologist before treatment.',
    related=[
        rel('blog-laser-hair-removal-side-effects.html', 'Laser Hair Removal Side Effects', 'Laser Hair Removal Side Effects'),
        rel('blog-laser-hair-removal-face.html', 'Laser Hair Removal Face', 'Laser Hair Removal on the Face'),
        rel('blog-laser-hair-removal-machine-indian-skin.html', 'Laser Hair Removal Indian Skin', 'Best Laser for Indian Skin'),
        rel('blog-laser-hair-removal-machine-price-india.html', 'Laser Hair Removal Machine Price', 'Laser Hair Removal Machine Price'),
    ],
    cta_t='Adding men&rsquo;s laser packages to your clinic?',
    cta_p='Book a 48-hour demo of the Pulse Wavelength Pro X.',
)

GUIDES += [DCT, LHM, LAS]
