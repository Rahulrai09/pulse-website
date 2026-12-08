KDOQI = 'https://guidelinecentral.com/guideline/22840'
FOREARM = 'https://link.springer.com/article/10.1007/s40620-025-02346-x'
ELDER = 'https://pure.qub.ac.uk/en/publications/arteriovenous-fistula-outcomes-in-the-elderly/'
BBMETA = 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4353636/'

PWS = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4296879'
OTA_IN = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11012689'
CALM = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10249291/'
AAP_IH = 'https://www.aafp.org/pubs/afp/issues/2019/0801/p186.html'

CP_IN = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10768957'
CP_PICO = 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9698849/'
CP_ORIG = 'https://pubmed.ncbi.nlm.nih.gov/22033354/'
KOSMO = 'https://www.kosmoderma.com/?p=13306'

# ---------------------------------------------------------------- TYPES OF AV FISTULA (10 Aug)
AVT = dict(file='blog-types-of-av-fistula.html', banner='Types of AV Fistula',
    date_iso='2026-08-10', date_txt='August 10, 2026',
    topic='Types of AV Fistula',
    title='AV Fistula Types: Radiocephalic vs Brachiocephalic | Pulse',
    desc='The types of AV fistula for dialysis compared: radiocephalic, brachiocephalic and brachiobasilic, plus AV grafts and shunts, with success rates for each.',
    h1='Types of AV Fistula: Radiocephalic, Brachiocephalic, Brachiobasilic',
    deck='Not every dialysis fistula is the same. Where the surgeon makes it, wrist, elbow or upper arm, changes how quickly it is ready and how long it lasts. Here is how the types compare.',
    cat='Renal Care', cat_url='/renal-care.html',
    mid='Running a dialysis unit?',
    snippet=('There are three main <strong>types of AV fistula</strong> for dialysis. A <strong>radiocephalic</strong> fistula is made at the wrist, a <strong>brachiocephalic</strong> fistula at the elbow, and a <strong>brachiobasilic</strong> fistula in the upper arm, where the deep vein is moved closer to the skin. '
             'Surgeons usually start as far down the arm as possible to save veins for later. When no vein is suitable, an <strong>AV graft</strong> (a soft tube) is used instead.'),
    body=f'''  <h2 id="why-type-matters">Why the Type Matters</h2>
  <p>An AV fistula joins an artery to a vein so the vein grows big enough for dialysis needles. The artery and vein the surgeon picks give the fistula its name. The choice affects how often the fistula fails to grow, how long it keeps working, and which veins are left for the future. For the basics, see {A('/blog-what-is-av-fistula.html', 'what an AV fistula is')}.</p>

  <h2 id="at-a-glance">The Types at a Glance</h2>
  {table(['Type', 'Where', 'Artery and vein', 'Main point'], [
        ['Radiocephalic (RC)', 'Wrist or forearm', 'Radial artery to cephalic vein', 'Usual first choice; saves upper-arm veins'],
        ['Brachiocephalic (BC)', 'Elbow', 'Brachial artery to cephalic vein', 'Used when wrist vessels are too small'],
        ['Brachiobasilic (BB)', 'Upper arm', 'Brachial artery to basilic vein, moved up', 'Used when the cephalic vein is not suitable'],
        ['AV graft', 'Forearm or upper arm', 'Artery and vein joined by a soft tube', 'When no vein is suitable for a fistula'],
  ])}
  <p>&ldquo;AV shunt&rdquo; is an older word for the same idea: blood shunted from an artery straight into a vein. Today it usually means a fistula or a graft.</p>
<!--MID-->

  <h2 id="radiocephalic">Radiocephalic Fistula (Wrist)</h2>
  <p>This is the classic first fistula. Starting at the wrist leaves the elbow and upper arm free for a second fistula if the first one fails.</p>
  <p>A 2025 meta-analysis in the Journal of Nephrology pooled 36 studies of forearm fistulas. It found:</p>
  <ul>
    <li><strong>Maturation failure:</strong> 24.7%, so about 1 in 4 never grew enough to use.</li>
    <li><strong>Still working without any repair:</strong> 68% at 1 year, 60% at 2 years and 55% at 3 years.</li>
    <li><strong>Infection:</strong> 3.9%; <strong>aneurysm (bulging):</strong> 3.6%.</li>
  </ul>

  <h2 id="brachiocephalic">Brachiocephalic Fistula (Elbow)</h2>
  <p>The brachial artery at the elbow is bigger, so more blood flows into the vein. A 2015 review in the Journal of Vascular Surgery looked at people over 65. Compared with elbow fistulas, wrist fistulas had lower success at 12 months, both before and after repairs (odds ratios 0.72 and 0.76).</p>
  <p>In plain words: in older people, an elbow fistula is more likely to keep working for a year. The trade-off is that it uses the upper-arm veins sooner. This is why the choice is made person by person.</p>

  <h2 id="brachiobasilic">Brachiobasilic Fistula (Upper Arm)</h2>
  <p>The basilic vein lies deep in the upper arm, too deep for needles. So the surgeon moves (transposes) it closer to the skin. This can be done in <strong>one operation</strong> or in <strong>two stages</strong>, with the vein moved a few weeks after the first join.</p>
  <p>A 2015 meta-analysis in PLOS ONE pooled 8 studies (849 patients, 859 fistulas). It found no clear difference in maturation or complications between one-stage and two-stage surgery. The authors called for larger trials before a firm answer.</p>

  <h2 id="av-graft">AV Graft: When There Is No Good Vein</h2>
  <p>An AV graft uses a soft synthetic tube to join the artery and vein. The National Kidney Foundation&rsquo;s KDOQI guideline (2019 update) moved away from &ldquo;fistula first for everyone&rdquo;. It asks each patient to have an <strong>ESKD Life-Plan</strong> that is reviewed every year, and says an AV access (fistula or graft) is reasonable when it fits that plan. See {A('/blog-av-fistula-vs-catheter-dialysis.html', 'AV fistula vs catheter vs graft')}.</p>

  <h2 id="how-surgeons-choose">How Surgeons Choose</h2>
  <ol>
    <li>An ultrasound scan maps the arteries and veins of both arms.</li>
    <li>The non-dominant arm is usually preferred (we suggest asking why if the other arm is chosen).</li>
    <li>The surgeon starts as low on the arm as the vessels allow.</li>
    <li>Age, diabetes, heart health and how soon dialysis is needed all shape the choice.</li>
  </ol>
  <p>For what happens on the day, see {A('/blog-av-fistula-surgery.html', 'AV fistula surgery')}.</p>

  <h2 id="india">For Patients in India</h2>
  <p>Many patients in India reach a nephrologist late and start dialysis through a neck catheter. We suggest asking about a fistula as soon as kidney function is falling, so there is time to choose the best type and let it mature. Fistula creation is covered under PM-JAY; see {A('/blog-what-is-av-fistula.html', 'AV fistula cost and PM-JAY')}.</p>

  <h2 id="questions">Questions to Ask Your Surgeon</h2>
  <ul>
    <li>Which type are you planning, and why this one?</li>
    <li>What did the vein scan show?</li>
    <li>If this fistula does not mature, what is the next option?</li>
    <li>For an upper-arm fistula, one operation or two?</li>
  </ul>

  <h2 id="for-dialysis-units">For Dialysis Units</h2>
  <p>Each type needles differently: upper-arm fistulas sit deeper and need careful technique. Pulse supplies PD-Canova AV fistula needles in 15G, 16G and 17G, plus dialysers, blood tubing and the PDM-6000 haemodialysis machine. See {A('/blog-av-fistula-needle-price-india.html', 'AV fistula needle sizes and price')}.</p>''',
    facts=[
        'The three main types are radiocephalic (wrist), brachiocephalic (elbow) and brachiobasilic (upper arm).',
        'About 1 in 4 forearm fistulas fail to mature (24.7% in a 2025 meta-analysis).',
        'In people over 65, elbow fistulas worked better at 12 months than wrist fistulas.',
        'One-stage and two-stage upper-arm fistulas showed no clear difference in maturation.',
        'KDOQI 2019 asks for a personal ESKD Life-Plan rather than fistula first for everyone.',
    ],
    faqs=[
        ('What are the types of AV fistula?', 'Radiocephalic (wrist), brachiocephalic (elbow) and brachiobasilic (upper arm). When no vein is suitable, an AV graft is used instead.'),
        ('Which AV fistula is best?', 'There is no single best. A wrist fistula saves veins for later; an elbow fistula worked better at 12 months in people over 65. The surgeon decides after a vein scan.'),
        ('What is a radiocephalic fistula?', 'A join between the radial artery and the cephalic vein at the wrist. It is usually the first fistula tried.'),
        ('What is a brachiocephalic fistula?', 'A join between the brachial artery and the cephalic vein at the elbow, used when wrist vessels are too small.'),
        ('What is a brachiobasilic fistula?', 'An upper-arm fistula in which the deep basilic vein is moved closer to the skin so it can be needled. It can be done in one or two operations.'),
        ('What is an AV shunt?', 'An older term for a direct connection from an artery to a vein for dialysis. Today it usually means an AV fistula or an AV graft.'),
        ('How often does a wrist fistula fail to mature?', 'About 1 in 4. A 2025 meta-analysis found a 24.7% maturation failure rate for forearm fistulas.'),
        ('What is the difference between an AV fistula and an AV graft?', 'A fistula joins your own artery and vein. A graft uses a soft synthetic tube between them, used when your veins are not suitable.'),
    ],
    sources=[
        f'<a href="{KDOQI}" {S}>KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update</a> (National Kidney Foundation; summary updated 31 January 2023)',
        f'<a href="{FOREARM}" {S}>Patency and maturation rates after forearm arteriovenous fistulas: meta-analysis</a> (Journal of Nephrology, 29 July 2025)',
        f'<a href="{ELDER}" {S}>Arteriovenous fistula outcomes in the elderly</a> (Journal of Vascular Surgery, December 2015)',
        f'<a href="{BBMETA}" {S}>One-stage vs two-stage brachiobasilic AV fistula: meta-analysis</a> (PLOS ONE, 9 March 2015)',
    ],
    disclaimer='This guide is general information, not medical advice. Your vascular surgeon and nephrologist will choose the right access for you.',
    related=[
        rel('blog-what-is-av-fistula.html', 'What Is an AV Fistula', 'What Is an AV Fistula?'),
        rel('blog-av-fistula-surgery.html', 'AV Fistula Surgery', 'AV Fistula Surgery'),
        rel('blog-av-fistula-vs-catheter-dialysis.html', 'AV Fistula vs Catheter', 'AV Fistula vs Catheter'),
        rel('blog-av-fistula-complications.html', 'AV Fistula Complications', 'AV Fistula Complications'),
    ],
    cta_t='Running a dialysis unit?',
    cta_p='Get a quote for Pulse PD-Canova fistula needles, dialysers and blood tubing.',
)

# ---------------------------------------------------------------- BIRTHMARK LASER (22 Aug)
BML = dict(file='blog-birthmark-laser-treatment.html', banner='Birthmark Laser Treatment',
    date_iso='2026-08-22', date_txt='August 22, 2026',
    topic='Birthmark Laser Treatment',
    title='Birthmark Laser Treatment: Types, Results, Sessions | Pulse',
    desc='Which birthmarks laser can treat: nevus of Ota, cafe-au-lait spots and port-wine stains. Results, sessions and when laser is not the first choice.',
    h1='Laser Treatment for Birthmarks: Which Ones, Results and Sessions',
    deck='Birthmarks are not all the same. Brown, blue-grey and red marks need different lasers, and some need no laser at all. Here is what the research shows for each.',
    cat='Aesthetics', cat_url='/aesthetics.html',
    mid='Adding pigment lasers to your clinic?',
    snippet=('<strong>Laser treatment for birthmarks</strong> depends on the type. Blue-grey marks like <strong>nevus of Ota</strong> respond well to 1064 nm lasers over several sessions. '
             'Brown <strong>cafe-au-lait spots</strong> respond less predictably and can come back. Red <strong>port-wine stains</strong> need a vascular laser and do best when treated early. '
             'Most <strong>strawberry marks (hemangiomas)</strong> in babies are treated with medicine first, not laser.'),
    body=f'''  <h2 id="types">Birthmark Types and the Right Approach</h2>
  {table(['Birthmark', 'Colour', 'Usual first approach'], [
        ['Nevus of Ota', 'Blue-grey, around the eye or cheek', 'Pigment laser (1064 nm)'],
        ['Cafe-au-lait spot', 'Light brown, flat', 'Pigment laser; results vary'],
        ['Port-wine stain', 'Pink to red, flat', 'Vascular laser, ideally early'],
        ['Infantile hemangioma (strawberry mark)', 'Bright red, raised', 'Watch or medicine; laser for leftover marks'],
  ])}
  <p>A dermatologist should confirm the type first, as the treatment depends on it (we suggest this before any laser).</p>

  <h2 id="nevus-of-ota">Nevus of Ota: The Best Results</h2>
  <p>Nevus of Ota is common in Asian skin and sits deep in the skin. A 2024 study from India (Journal of Clinical Medicine, authors from Chandigarh and Mumbai) treated 21 patients with deep birthmarks using a Q-switched 1064 nm laser:</p>
  <ul>
    <li>Average of about 6 sessions, 3 weeks apart.</li>
    <li>At 6 months, 38% had excellent clearance (over 90%) and another 24% had good clearance (75% to 90%).</li>
    <li>Another 24% had moderate clearance (50% to 74%), so most patients saw at least half the mark fade.</li>
    <li>The authors judged the approach safe and effective for Indian skin.</li>
  </ul>
<!--MID-->

  <h2 id="cafe-au-lait">Cafe-au-Lait Spots: Less Predictable</h2>
  <p>A 2023 meta-analysis in the European Journal of Medical Research pooled 19 studies with 991 patients:</p>
  <ul>
    <li>43% of patients reached at least 75% clearance; 75% reached at least 50%.</li>
    <li>The spots came back in about 13% of patients.</li>
    <li>The 1064 nm Q-switched laser did best, with at least 75% clearance in 51% and very low rates of dark or light patches (under 1%).</li>
  </ul>
  <p>So patients should expect lightening rather than a guaranteed full clear, and may need top-ups. The review notes that a spot&rsquo;s size, colour, location and border all affect how well it responds, so we suggest asking your dermatologist what to expect for yours.</p>

  <h2 id="port-wine-stain">Port-Wine Stains: Treat Early</h2>
  <p>A 2015 review in Clinical, Cosmetic and Investigational Dermatology says port-wine stains affect 0.3% to 0.5% of people. Without treatment, they tend to darken with age and can thicken. The pulsed dye laser is the most common and best-studied treatment, and early treatment gives better results. The review also lists intense pulsed light (IPL) among the light-based options.</p>
  <p>Port-wine stains usually need a long course of sessions. We suggest families see a dermatologist in the baby&rsquo;s first months to discuss timing.</p>

  <h2 id="hemangioma">Strawberry Marks (Hemangiomas): Medicine First</h2>
  <p>The American Academy of Pediatrics 2019 guideline says infantile hemangiomas occur in up to about 5% of infants, and most are small and fade on their own. They grow fastest between 1 and 3 months of age. When treatment is needed, <strong>oral propranolol is the first-line therapy</strong>. Laser and surgery are mainly used for skin changes left after the mark shrinks.</p>
  <p>Marks near the eye, nose or lips, and large marks on the face, need early review by a doctor.</p>

  <h2 id="sessions">Sessions and What to Expect</h2>
  <ul>
    <li>Several sessions, usually a few weeks apart.</li>
    <li>Redness, swelling or crusting for a few days is common after pigment lasers.</li>
    <li>On brown skin, temporary dark patches can follow; sunscreen helps (we suggest daily use during the course).</li>
    <li>Results build slowly over months.</li>
  </ul>
  <p>For side effects of pico lasers, see {A('/blog-pico-laser-side-effects.html', 'pico laser side effects')}.</p>

  <h2 id="questions">Questions to Ask Before Treatment</h2>
  <p>We suggest asking these at the first visit:</p>
  <ul>
    <li>What type of birthmark is this, and are you sure of the diagnosis?</li>
    <li>Which laser and wavelength will you use, and why?</li>
    <li>Will you do a test patch first?</li>
    <li>How many sessions do you expect, and how far apart?</li>
    <li>What result is realistic: full clearing or lightening?</li>
    <li>What happens if the mark comes back?</li>
  </ul>

  <h2 id="limits">What Laser Cannot Promise</h2>
  <p>The studies above show good results for many people, but not for everyone. In the Indian study, about 1 in 7 patients had only mild or no clearing. Cafe-au-lait spots can return. Setting honest goals at the start avoids disappointment later.</p>

  <h2 id="children">Birthmarks in Children</h2>
  <p>Many parents ask about the right age. Port-wine stains are one case where earlier treatment helps, as the review above notes. For other marks, timing depends on the type, size and the child&rsquo;s comfort with the procedure. We suggest a paediatric dermatologist decide.</p>

  <h2 id="for-clinics">For Clinics</h2>
  <p>A clinic treating birthmarks needs a 1064 nm pigment laser and, for red marks, a vascular light source. Pulse supplies the Pi-Code picosecond laser (1064 and 532 nm), which lists nevus of Ota, cafe-au-lait spots and birthmarks among its uses, and the BBL Super IPL + DPL, with filters for vascular and pigmented lesions. See {A('/blog-picosecond-laser-price-india.html', 'picosecond laser price in India')}.</p>''',
    facts=[
        'Nevus of Ota responds best: 38% excellent and 24% good clearance at 6 months in an Indian study.',
        'Cafe-au-lait spots: 43% reached 75% clearance, and about 13% came back (2023 meta-analysis).',
        'Port-wine stains darken with age; early treatment gives better results.',
        'Most strawberry marks fade on their own; propranolol is first-line when treatment is needed.',
        'The 1064 nm laser gave the best cafe-au-lait results with very few pigment side effects.',
    ],
    faqs=[
        ('Can laser remove birthmarks?', 'Many, yes, but it depends on the type. Nevus of Ota responds well, cafe-au-lait spots respond less predictably, and port-wine stains need many sessions.'),
        ('Which laser is best for birthmarks?', 'A 1064 nm laser suits blue-grey and brown marks such as nevus of Ota and cafe-au-lait spots. Red port-wine stains need a vascular laser or light source.'),
        ('How many sessions are needed for birthmark removal?', 'Usually several. In an Indian study of deep birthmarks, patients had about 6 sessions, 3 weeks apart.'),
        ('Can cafe-au-lait spots come back after laser?', 'Yes. In a 2023 meta-analysis they came back in about 13% of patients.'),
        ('At what age can a port-wine stain be treated?', 'Early treatment gives better results, so families should see a dermatologist in the first months of life to plan it.'),
        ('Is laser used for strawberry marks in babies?', 'Usually not first. Most fade on their own, and oral propranolol is first-line when treatment is needed. Laser is mainly for leftover marks.'),
        ('Is birthmark laser treatment safe for Indian skin?', 'With the right laser and settings, yes. An Indian study found a 1064 nm laser safe and effective for deep birthmarks.'),
        ('Does Pulse supply lasers for birthmark treatment?', 'Yes. Pulse supplies the Pi-Code picosecond laser and the BBL Super IPL + DPL. Message +91 90711 01108 for a demo.'),
    ],
    sources=[
        f'<a href="{OTA_IN}" {S}>Laser therapies for dermal hyperpigmentation in skin of colour, with an Indian cohort</a> (Journal of Clinical Medicine, 5 April 2024)',
        f'<a href="{CALM}" {S}>Laser treatment for cafe-au-lait macules: systematic review and meta-analysis</a> (European Journal of Medical Research, 8 June 2023)',
        f'<a href="{PWS}" {S}>Laser treatment of port-wine stains</a> (Clinical, Cosmetic and Investigational Dermatology, 12 January 2015)',
        f'<a href="{AAP_IH}" {S}>Infantile hemangioma: AAP guideline for management</a> (American Family Physician, 1 August 2019)',
    ],
    disclaimer='This guide is general information, not medical advice. Have any birthmark checked by a dermatologist, and a child&rsquo;s by a paediatric dermatologist.',
    related=[
        rel('blog-pico-laser-treatment.html', 'Pico Laser Treatment', 'Pico Laser Treatment'),
        rel('blog-pigmentation-laser-treatment-cost-india.html', 'Pigmentation Laser Treatment Cost', 'Pigmentation Laser Treatment Cost'),
        rel('blog-pico-laser-side-effects.html', 'Pico Laser Side Effects', 'Pico Laser Side Effects'),
        rel('blog-ipl-side-effects.html', 'IPL Side Effects', 'IPL Side Effects'),
    ],
    cta_t='Adding pigment lasers to your clinic?',
    cta_p='Book a 48-hour demo of the Pulse Pi-Code.',
)

# ---------------------------------------------------------------- CARBON PEEL (5 Sep)
CPL = dict(file='blog-carbon-peel-laser.html', banner='Carbon Peel Laser',
    date_iso='2026-09-05', date_txt='September 5, 2026',
    topic='Carbon Peel Laser',
    title='Carbon Peel Laser: Cost, Benefits and Results | Pulse',
    desc='Carbon laser peel in India: how it works, cost per session, results for acne and open pores in Indian skin, sessions, side effects and who should avoid it.',
    h1='Carbon Peel Laser Treatment: Cost, Benefits and Results',
    deck='The carbon peel, also called the Hollywood peel, is one of the quickest laser facials. Here is what it does for acne and pores, what Indian studies found, and what it costs.',
    cat='Aesthetics', cat_url='/aesthetics.html',
    mid='Adding carbon peel to your clinic?',
    snippet=('A <strong>carbon peel laser</strong> treatment coats the face in a thin carbon layer, then a <strong>1064 nm laser</strong> heats and lifts it off, cleaning pores and calming oil. '
             'In an Indian study of 35 people with acne, <strong>80% improved by more than 80%</strong> after 3 sessions. '
             'One clinic chain lists it at <strong>Rs 6,000 to Rs 12,000 a session</strong>. Mild redness is the most common side effect.'),
    body=f'''  <h2 id="how-it-works">How a Carbon Peel Works</h2>
  <ol>
    <li>A thin carbon cream is spread on the face and left for 10 to 25 minutes, depending on the protocol.</li>
    <li>A 1064 nm laser passes over the skin. The dark carbon soaks up the light and heats up.</li>
    <li>The heat breaks up the carbon, which lifts off with dead skin and oil from the pores.</li>
  </ol>
  <p>Studies describe two laser steps: a gentler long-pulse pass to warm the skin, then a short, strong pulse to break up the carbon. A split-face trial from Seoul National University (Journal of the American Academy of Dermatology, 2012) used this dual approach on 22 patients. After 3 sessions, inflammatory acne fell by 58.6% on the treated side, while the untreated side got 5% worse.</p>

  <h2 id="cost">Carbon Peel Laser Cost in India</h2>
  {table(['Item', 'Price', 'Source'], [
        ['Carbon laser peel, per session', 'Rs 6,000 to 12,000', 'Kosmoderma, Chennai price guide'],
        ['Course of 3 sessions', 'About Rs 18,000 to 36,000', 'Our calculation'],
  ])}
  <p>Prices vary by city, clinic and laser. Metro clinics led by dermatologists usually charge more. We suggest asking whether the price is per session or a package.</p>
<!--MID-->

  <h2 id="indian-study">What an Indian Study Found for Acne</h2>
  <p>Doctors at Command Hospital Air Force, Bangalore, treated 35 adults with moderate to severe acne (Journal of Cutaneous and Aesthetic Surgery, 2023):</p>
  <ul>
    <li><strong>Protocol:</strong> 3 sessions, 2 weeks apart, with a 1064 nm laser in long-pulse then Q-switched mode.</li>
    <li><strong>Results:</strong> 80% improved by more than 80%, and the other 20% by 50% to 80%. None failed to respond.</li>
    <li><strong>Side effects:</strong> redness in 20%, mild pain in one person, and no dark or light patches.</li>
  </ul>
  <p>The study had no comparison group and short follow-up, so we read it as promising, not proof.</p>

  <h2 id="pores">Open Pores, Oil and Texture</h2>
  <p>A 2022 study in Medicina treated 32 people with a carbon mask and a picosecond laser, 3 sessions a month apart. Before treatment, no one had pore-free skin and 31% had moderate pores. Afterwards, 88% had minimal or no visible pores, and every patient rated their skin as improved. The only side effect was brief redness in 6 people.</p>

  <h2 id="good-for">Who It Suits, and Who Should Wait</h2>
  {table(['Good for', 'Not the right tool for'], [
        ['Oily skin and open pores', 'Deep acne scars (see CO2 or RF microneedling)'],
        ['Mild to moderate acne', 'Melasma as the main problem'],
        ['Dull skin before an event', 'Active skin infection or broken skin'],
  ])}
  <p>We suggest avoiding it on sunburnt or freshly waxed skin, and telling the doctor about acne medicines such as isotretinoin. People who are pregnant or have very sensitive or eczema-prone skin should check with their doctor first (we suggest). For deeper scars, see {A('/blog-co2-laser-treatment-cost-india.html', 'CO2 laser treatment cost')}.</p>

  <h2 id="sessions">How Many Sessions?</h2>
  <p>Both studies above used 3 sessions: 2 weeks apart in the Indian acne study and a month apart in the pores study. Many people book a single session before an event for a quick glow, but acne and pores need a course (we suggest at least 3 sessions for these).</p>

  <h2 id="hollywood-peel">Is It the Same as a Hollywood Peel?</h2>
  <p>Yes. &ldquo;Hollywood peel&rdquo;, &ldquo;carbon facial&rdquo; and &ldquo;carbon laser peel&rdquo; usually mean the same treatment. Some clinics use a brand name for their own version. The core steps stay the same: carbon layer, then a 1064 nm laser.</p>

  <h2 id="questions">Questions to Ask the Clinic</h2>
  <p>We suggest asking:</p>
  <ul>
    <li>Which laser do you use, and is it a medical-grade 1064 nm device?</li>
    <li>Who does the treatment: a dermatologist or a trained technician?</li>
    <li>Is the price per session or for a package?</li>
    <li>What should I stop using before the session?</li>
  </ul>

  <h2 id="aftercare">Aftercare</h2>
  <ul>
    <li>Expect mild redness for a few hours.</li>
    <li>Use a gentle cleanser and moisturiser that day.</li>
    <li>Use sunscreen daily, especially on brown skin.</li>
    <li>Avoid scrubs and strong acids for a few days (we suggest).</li>
    <li>Do not pick at any small flakes; let them come off on their own.</li>
  </ul>

  <h2 id="vs-others">Carbon Peel vs HydraFacial vs Chemical Peel</h2>
  <p>A carbon peel uses laser heat, a HydraFacial uses suction and serums, and a chemical peel uses acids. For oily, acne-prone skin, carbon peel is often chosen for its short downtime. See {A('/blog-hydrafacial-cost-india.html', 'HydraFacial cost in India')} to compare.</p>

  <h2 id="for-clinics">For Clinics</h2>
  <p>Carbon peel is quick, repeatable and popular, so it suits clinics looking for a steady service. It needs a 1064 nm laser. Pulse supplies the Pi-Code picosecond laser, with 1064 and 532 nm wavelengths and long-pulse modes, which also treats tattoos and pigmentation. See {A('/blog-pico-laser-treatment.html', 'pico laser treatment')} and {A('/blog-picosecond-laser-price-india.html', 'picosecond laser price')}.</p>''',
    facts=[
        'A carbon peel uses a 1064 nm laser to heat and lift a thin carbon layer off the skin.',
        'One clinic chain lists it at Rs 6,000 to Rs 12,000 a session.',
        'In an Indian acne study, 80% of 35 patients improved by more than 80% after 3 sessions.',
        'In a pores study, 88% had minimal or no visible pores after 3 sessions.',
        'Redness is the most common side effect; no pigment changes in the Indian study.',
    ],
    faqs=[
        ('What is a carbon peel laser treatment?', 'A thin carbon cream is applied to the face, then a 1064 nm laser heats and lifts it off, cleaning pores and reducing oil.'),
        ('How much does a carbon peel cost in India?', 'One clinic chain lists Rs 6,000 to Rs 12,000 a session. Prices vary by city and clinic.'),
        ('Is carbon peel good for acne?', 'An Indian study of 35 adults found 80% improved by more than 80% after 3 sessions, 2 weeks apart.'),
        ('Does carbon peel reduce open pores?', 'In a 2022 study, 88% of patients had minimal or no visible pores after 3 monthly sessions.'),
        ('How many carbon peel sessions are needed?', 'Studies used 3 sessions, 2 to 4 weeks apart. A single session gives a short-term glow.'),
        ('What are the side effects of carbon peel?', 'Mostly mild redness for a few hours. The Indian study found no dark or light patches.'),
        ('Is carbon peel safe for Indian skin?', 'In the Indian study of skin of colour, it caused redness in 20% and no pigment changes. Sunscreen afterwards is important.'),
        ('Which laser is used for carbon peel?', 'A 1064 nm Nd:YAG laser, either Q-switched or picosecond, often with a long-pulse warm-up pass.'),
    ],
    sources=[
        f'<a href="{CP_IN}" {S}>Efficacy of carbon peel laser in acne vulgaris in skin of colour</a> (Journal of Cutaneous and Aesthetic Surgery, July&ndash;September 2023)',
        f'<a href="{CP_PICO}" {S}>Carbon peeling laser treatment to improve skin texture, pores and acne</a> (Medicina, 18 November 2022)',
        f'<a href="{CP_ORIG}" {S}>Dual-mode 1064 nm Nd:YAG laser with carbon suspension for acne: randomised split-face study</a> (Journal of the American Academy of Dermatology, April 2012)',
        f'<a href="{KOSMO}" {S}>Skin lightening treatment cost in Chennai</a> (Kosmoderma price guide): carbon laser peel price',
    ],
    disclaimer='Prices are published ranges and change often. This guide is general information, not medical advice; see a dermatologist before treatment.',
    related=[
        rel('blog-pico-laser-treatment.html', 'Pico Laser Treatment', 'Pico Laser Treatment'),
        rel('blog-pico-laser-side-effects.html', 'Pico Laser Side Effects', 'Pico Laser Side Effects'),
        rel('blog-co2-laser-treatment-cost-india.html', 'CO2 Laser Treatment Cost', 'CO2 Laser Treatment Cost'),
        rel('blog-laser-skin-whitening.html', 'Laser Skin Whitening', 'Laser Skin Whitening'),
    ],
    cta_t='Adding carbon peel to your clinic?',
    cta_p='Book a 48-hour demo of the Pulse Pi-Code.',
)

GUIDES += [AVT, BML, CPL]
