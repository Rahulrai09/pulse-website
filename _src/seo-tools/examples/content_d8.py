MAYO = 'https://www.mayoclinic.org/tests-procedures/laser-hair-removal/about/pac-20394555'
SP_LHR = 'https://ncbi.nlm.nih.gov/books/NBK507861'
JAAD = 'https://pubmed.ncbi.nlm.nih.gov/14576669/'
IND_YAG = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2840900'
IND_DIODE = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11086926/'
HL_LHR = 'https://www.healthline.com/health/beauty-skin-care/laser-hair-removal-side-effects'
HL_HF = 'https://www.healthline.com/health/what-is-hydrafacial'
JCAD = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9762628'
DS2008 = 'https://pubmed.ncbi.nlm.nih.gov/19146604/'
LCOCT = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10983707/'
SIA = 'https://www.spinal.co.uk/wp-content/uploads/2025/08/Manual-Wheelchair-Parts-information-sheet.pdf'
WHO_WC = 'https://www.who.int/publications/i/item/9789241547482'
WHO_WSTP = 'https://www.who.int/publications-detail/wheelchair-service-training-package---basic-level'

# ---------------------------------------------------------------- LASER HAIR REMOVAL SIDE EFFECTS
LHR = dict(date_iso='2026-08-07', date_txt='August 7, 2026',
    file='blog-laser-hair-removal-side-effects.html', banner='Laser Hair Removal Side Effects',
    topic='Laser Hair Removal Side Effects',
    title='Laser Hair Removal Side Effects: Face and Body | Pulse',
    desc='Laser hair removal side effects: redness, swelling, skin colour changes and rare burns. Face, underarm and bikini areas, Indian skin, cancer and pregnancy.',
    h1='Laser Hair Removal Side Effects: What Is Normal and What Is Not',
    deck='Most side effects of laser hair removal are mild and fade within hours. Here is what to expect, what is rare, and how Indian skin can stay safe.',
    cat='Aesthetics', cat_url='/aesthetics.html',
    mid='Setting up laser hair removal at your clinic?',
    snippet=('The common <strong>side effects of laser hair removal</strong> are <strong>redness, swelling and mild discomfort</strong>, which usually go away within a few hours, and <strong>skin colour changes</strong> (darker or lighter patches). '
             'Mayo Clinic says blistering, crusting, scarring and changes in skin texture are uncommon. Rarely, hair grows thicker around the treated area. '
             'The risk is higher on brown skin and after sun exposure, so the right laser and settings matter.'),
    body=f'''  <h2 id="common-side-effects">Common Side Effects of Laser Hair Removal</h2>
  <p>Laser hair removal works by heating the dark pigment in the hair. The heat damages the follicle so the hair grows back slower. Because the skin also takes some heat, short-term reactions are normal.</p>
  {table(['Side effect', 'What it looks like', 'How long it lasts'], [
        ['Redness', 'Pink or red skin around each hair', 'Usually a few hours'],
        ['Swelling', 'Small bumps around the follicles', 'Usually a few hours to a day'],
        ['Discomfort', 'A snap, like a rubber band, during the shot; warmth after', 'During and just after the session'],
        ['Skin colour change', 'Darker or lighter patches', 'Usually temporary; rarely lasting'],
  ])}
  <p>Mayo Clinic says mild skin colour changes, swelling and discomfort are common and usually go away within a few hours. Healthline adds that pigment changes are usually temporary. Lighter skin tends to get darker spots, and darker skin may get lighter ones.</p>

  <h2 id="rare-side-effects">Rare Side Effects</h2>
  <ul>
    <li><strong>Blisters, crusting and burns.</strong> Mayo Clinic lists these as uncommon. They are more likely with the wrong settings or after a tan.</li>
    <li><strong>Scarring and changes in skin texture.</strong> Also uncommon.</li>
    <li><strong>More hair, not less.</strong> Called paradoxical hypertrichosis. StatPearls says it may rarely occur, more often with IPL machines.</li>
    <li><strong>Eye injury.</strong> StatPearls notes eye injuries can happen by accident. This is why both the patient and the operator wear laser goggles.</li>
  </ul>
  <p>A large 2003 study in the Journal of the American Academy of Dermatology found laser hair removal has a low rate of side effects, and most get better on their own. The highest rate was in darker skin treated with the older ruby laser.</p>
<!--MID-->

  <h2 id="side-effects-on-face">Side Effects on the Face, Underarms and Bikini Area</h2>
  <p>The same side effects can happen on any body part. A few points by area:</p>
  {table(['Area', 'What to watch for'], [
        ['Face and upper lip', 'Facial skin is more exposed to the sun, so colour changes are more likely if you skip sunscreen. Mayo Clinic says it should not be used on the eyelids, eyebrows or the area around them.'],
        ['Underarms', 'Redness and bumps are common for a few hours. Avoid deodorant on broken skin until it settles (we suggest).'],
        ['Bikini and pubic area', 'Thin, sensitive skin feels more pain. Tight clothes can rub; wear loose cotton for a day (we suggest).'],
  ])}
  <p>In a 2024 Indian study of diode laser for facial hair, the most common side effect was pain, followed by redness and swelling around the follicles. The authors found diode laser safe even in darker skin.</p>

  <h2 id="indian-skin">Laser Hair Removal Side Effects on Indian Skin</h2>
  <p>Brown skin has more melanin, so it absorbs more of the laser&rsquo;s energy. Mayo Clinic says the risk of colour changes is higher in brown and Black skin and in people who do not avoid the sun before or after treatment.</p>
  <p>The answer is the right laser, not avoiding laser:</p>
  <ul>
    <li><strong>Diode (about 810 nm):</strong> StatPearls says it is safer in darker skin (skin types I to V).</li>
    <li><strong>Nd:YAG (1,064 nm):</strong> absorbed less by melanin and suited to skin types I to VI. An Indian study of six Nd:YAG sessions found it safe and effective for Indian patients.</li>
    <li><strong>IPL:</strong> less precise; more care needed on brown skin.</li>
  </ul>
  <p>See our guide to the {A('/blog-laser-hair-removal-machine-indian-skin.html', 'best laser hair removal machine for Indian skin')}.</p>

  <h2 id="long-term-side-effects">Long-Term Side Effects: Cancer, Infertility and Pregnancy</h2>
  <ul>
    <li><strong>Cancer:</strong> Healthline calls it a myth that laser hair removal causes cancer.</li>
    <li><strong>Infertility:</strong> Healthline also calls this a myth.</li>
    <li><strong>Pregnancy:</strong> It is not recommended during pregnancy, because no human studies have proven it safe. Wait until after delivery.</li>
    <li><strong>Permanent effects:</strong> Lasting colour change or scarring is rare and mostly linked to untrained operators, home devices or recent tanning.</li>
  </ul>

  <h2 id="how-to-avoid-side-effects">How to Avoid Side Effects</h2>
  <p>Mayo Clinic gives this advice before treatment:</p>
  <ol>
    <li>Avoid the sun and tanning; use SPF 30 or higher.</li>
    <li>Stop waxing, plucking or threading at least 4 weeks before.</li>
    <li>Shave the area the day before.</li>
    <li>Choose a trained professional. Be careful with salons where non-medical staff do it.</li>
  </ol>
  <p>Most people need 4 to 8 sessions, a few weeks apart. Tell your doctor about any medicines that make skin sun-sensitive.</p>

  <h2 id="for-clinics">For Clinics</h2>
  <p>Side effects depend a lot on the machine. Good cooling at the tip, the right wavelength for Indian skin and accurate energy settings all lower the risk. Pulse supplies the {A('/aesthetics/wavelength-pro-x/', 'Wavelength Pro X diode laser hair removal machine')} to Indian clinics, with a 48-hour demo and 96-hour service. See {A('/blog-laser-hair-removal-cost-india.html', 'laser hair removal cost in India')} for what patients pay.</p>''',
    facts=[
        'Common side effects are redness, swelling, discomfort and skin colour changes; they usually fade within hours.',
        'Blistering, crusting, scarring and texture change are uncommon (Mayo Clinic).',
        'Paradoxical hair growth is rare, and more common with IPL (StatPearls).',
        'Diode and Nd:YAG lasers are safer for darker skin.',
        'Laser hair removal is not linked to cancer or infertility, but is not recommended in pregnancy.',
    ],
    faqs=[
        ('What are the side effects of laser hair removal?', 'Common ones are redness, swelling, discomfort and darker or lighter patches, which usually go away within hours. Uncommon ones are blistering, crusting, scarring and texture change.'),
        ('What are the side effects of laser hair removal on the face?', 'The same as other areas: redness, swelling and colour changes. Facial skin is more exposed to the sun, so use sunscreen. Lasers should not be used on the eyelids or eyebrows.'),
        ('Does laser hair removal cause cancer?', 'No. Healthline calls it a myth that laser hair removal causes cancer.'),
        ('Are there long-term side effects of laser hair removal?', 'Lasting effects are rare. Permanent colour change or scarring is mostly linked to untrained operators, home devices or a recent tan.'),
        ('Is laser hair removal safe for Indian skin?', 'Yes, with the right laser and settings. Diode and Nd:YAG lasers are safer for brown skin, and Indian studies found them safe and effective.'),
        ('Can laser hair removal cause infertility?', 'No. Healthline calls this a myth. Talk to your doctor if you are trying to conceive.'),
        ('Can I do laser hair removal during pregnancy?', 'It is not recommended, because no human studies have proven it safe in pregnancy. Wait until after delivery.'),
        ('Can laser hair removal make hair grow more?', 'Rarely. This is called paradoxical hypertrichosis. StatPearls says it is more common with IPL.'),
    ],
    sources=[
        f'<a href="{MAYO}" {S}>Laser hair removal</a> (Mayo Clinic): common and uncommon side effects, brown skin risk, preparation, 4 to 8 treatments',
        f'<a href="{SP_LHR}" {S}>Laser Hair Removal</a> (StatPearls, NCBI Bookshelf): wavelengths by skin type, adverse effects, paradoxical hypertrichosis',
        f'<a href="{JAAD}" {S}>Incidence of side effects after laser hair removal</a> (J Am Acad Dermatol, November 2003)',
        f'<a href="{IND_YAG}" {S}>Long-pulsed 1064 nm Nd:YAG laser hair removal in Indian patients</a> (Journal of Cutaneous and Aesthetic Surgery)',
        f'<a href="{IND_DIODE}" {S}>Diode laser hair reduction in skin of colour</a> (2024, PMC): pain, redness and swelling most common',
        f'<a href="{HL_LHR}" {S}>Laser Hair Removal Side Effects</a> (Healthline, medically reviewed): cancer and infertility myths, pregnancy',
    ],
    disclaimer='This guide is general information, not medical advice. Talk to a dermatologist before laser treatment.',
    related=[
        rel('blog-laser-hair-removal-machine-indian-skin.html', 'Laser Hair Removal Indian Skin', 'Best Laser for Indian Skin'),
        rel('blog-laser-hair-removal-machine-price-india.html', 'Laser Hair Removal Machine Price', 'Laser Hair Removal Machine Price'),
        rel('blog-co2-laser-treatment-cost-india.html', 'CO2 Laser Treatment Cost', 'CO2 Laser Treatment Cost'),
        rel('blog-hydrafacial-benefits.html', 'Hydrafacial Benefits', 'Hydrafacial Benefits'),
    ],
    cta_t='Adding laser hair removal to your clinic?',
    cta_p='Book a 48-hour demo of the Pulse Wavelength Pro X diode laser.',
)

# ---------------------------------------------------------------- HYDRAFACIAL BENEFITS
HF = dict(date_iso='2026-08-21', date_txt='August 21, 2026',
    file='blog-hydrafacial-benefits.html', banner='Hydrafacial Benefits',
    topic='Hydrafacial Benefits',
    title='Hydrafacial Benefits, Side Effects and Results | Pulse',
    desc='Hydrafacial benefits for skin, acne, pores and glow, what the studies show, side effects, before and after results, how often to get one and the cost.',
    h1='Hydrafacial Benefits: What It Does for Your Skin',
    deck='A hydrafacial cleans, exfoliates, extracts and hydrates in one session. Here are its real benefits, what the research shows, and its side effects.',
    cat='Aesthetics', cat_url='/aesthetics.html',
    mid='Adding hydrafacial to your clinic or salon?',
    snippet=('The main <strong>hydrafacial benefits</strong> are <strong>cleaner pores, smoother texture, more even tone and hydrated, glowing skin</strong>, with no downtime. '
             'A small 2008 study of 20 women found fewer fine lines, smaller pores and less pigmentation after six sessions. '
             'A 2022 study found a series of six treatments improved skin in people with mild to moderate acne. '
             'Side effects are usually mild redness or a few breakouts.'),
    body=f'''  <h2 id="what-is-a-hydrafacial">What Is a Hydrafacial?</h2>
  <p>A hydrafacial is a machine facial, also called <strong>hydradermabrasion</strong>. Healthline describes three steps:</p>
  <ol>
    <li><strong>Cleanse and exfoliate:</strong> a spiral wand and a mild peel remove dead skin.</li>
    <li><strong>Extract:</strong> gentle suction pulls dirt and oil out of the pores.</li>
    <li><strong>Hydrate:</strong> a serum with antioxidants is pushed into the skin.</li>
  </ol>
  <p>Each session takes less than an hour and needs no downtime.</p>

  <h2 id="hydrafacial-benefits">Hydrafacial Benefits</h2>
  {table(['Benefit', 'What it means for your skin'], [
        ['Clean pores', 'Suction removes oil and dirt from blackheads and whiteheads'],
        ['Smoother texture', 'Exfoliation removes dead skin cells'],
        ['Hydration and glow', 'Serums add moisture, so skin looks plump and bright'],
        ['More even tone', 'Studies report less pigmentation after a series'],
        ['Fewer fine lines', 'Seen in a 2008 study after six sessions'],
        ['No downtime', 'You can go back to work the same day'],
        ['Suits most skin types', 'It is gentle, with no needles or heat'],
  ])}
<!--MID-->

  <h2 id="what-studies-show">What the Studies Show</h2>
  <p>Research on hydrafacial is still small, so it is worth knowing what has been tested:</p>
  <ul>
    <li><strong>2008 study (Dermatologic Surgery):</strong> 20 women aged 34 to 56 had six hydradermabrasion sessions with an antioxidant serum. Their skin showed a thicker top layer and more antioxidants. Healthline notes they had smaller pores, less pigmentation and fewer fine lines than women who used serum alone.</li>
    <li><strong>2022 acne study (Journal of Clinical and Aesthetic Dermatology):</strong> 20 adults with mild to moderate acne had six treatments, one every two weeks. The authors report better skin, and treatments were well tolerated. One author worked for the maker, so we suggest reading it with that in mind.</li>
    <li><strong>2024 imaging study:</strong> skin scans of 8 volunteers showed signs of skin renewal after treatment.</li>
  </ul>
  <p>Before 2022, Healthline noted there were no clinical studies on hydrafacial for acne. The newer study is a start, but it is small.</p>

  <h2 id="benefits-for-acne">Hydrafacial Benefits for Acne, Dry Skin and Oily Skin</h2>
  <ul>
    <li><strong>Acne:</strong> best for mild to moderate acne and blackheads. The 2022 study left out cystic acne. For active, painful acne, see a dermatologist first.</li>
    <li><strong>Oily skin:</strong> suction clears oil from the pores, so skin feels less greasy for a while.</li>
    <li><strong>Dry skin:</strong> the hydrating serum step adds moisture.</li>
    <li><strong>Dull skin:</strong> most people see a glow right after one session.</li>
  </ul>

  <h2 id="hydrafacial-vs-facial">Hydrafacial vs Regular Facial vs Microdermabrasion</h2>
  {table(['Point', 'Regular facial', 'Microdermabrasion', 'Hydrafacial'], [
        ['How it exfoliates', 'Scrub or mask by hand', 'Crystals or a diamond tip', 'Water-based wand and mild peel'],
        ['Extraction', 'By hand', 'No', 'Gentle suction'],
        ['Serum step', 'Sometimes', 'No', 'Yes, pushed into the skin'],
        ['Downtime', 'None', 'Mild redness', 'None'],
  ])}
  <p>The 2022 acne study describes hydradermabrasion as giving benefits similar to microdermabrasion, but without harsh, rough surfaces on the skin. In that study, each session had a cleansing and peeling step with glycolic and salicylic acid, an exfoliation step and blue LED light.</p>

  <h2 id="who-should-get-one">Who Should Get a Hydrafacial?</h2>
  <p>It suits most people who want cleaner, brighter skin without needles, heat or downtime. It is a good first treatment for people new to clinic skin care. It is also used before events, because the glow shows the same day. If you have deep acne scars, deep wrinkles or heavy pigmentation, we suggest asking a dermatologist whether a stronger treatment, such as a laser or RF microneedling, would suit you better. A hydrafacial can still be used between those treatments to keep the skin clean and hydrated.</p>

  <h2 id="side-effects">Hydrafacial Side Effects</h2>
  <p>Healthline says the treatment should not cause pain or redness, though you feel light pressure from the wand. Breakouts are possible. Mild redness or tightness for a few hours is also reported (we suggest giving your skin a day before make-up).</p>
  <p>Avoid it if you have an active rash, such as a rosacea flare. Ask a doctor first if you are pregnant, have very sensitive skin or are allergic to any ingredient.</p>

  <h2 id="before-and-after">Before and After: When Will You See Results?</h2>
  <p>Glow and softness show right after one session. Changes in pores, tone and fine lines build up over a series. Healthline notes that suggested gaps vary from every 2 weeks to every 4 weeks. Both studies above used six sessions.</p>

  <h2 id="hydrafacial-cost">Hydrafacial Cost in India</h2>
  <p>In India, one session usually costs Rs 1,500 to Rs 10,000, depending on the city and clinic. See our {A('/blog-hydrafacial-cost-india.html', 'hydrafacial price in India')} guide.</p>

  <h2 id="for-clinics">For Clinics and Salons</h2>
  <p>Hydrafacial is one of the easiest treatments to add: no downtime, a short session and repeat visits. Pulse supplies the {A('/aesthetics/hydrafrac/', 'Hydrafrac hydrafacial machine')} for skin clinics and salons in India. See {A('/blog-hydrafacial-machine-price-india.html', 'hydrafacial machine price')}.</p>''',
    facts=[
        'A hydrafacial cleans, exfoliates, extracts and hydrates in one session, with no downtime.',
        'A 2008 study of 20 women found smaller pores, less pigmentation and fewer fine lines after six sessions.',
        'A 2022 study found six treatments improved skin in mild to moderate acne.',
        'Side effects are usually mild: light pressure, some redness or a few breakouts.',
        'A session in India usually costs Rs 1,500 to Rs 10,000.',
    ],
    faqs=[
        ('What are the benefits of a hydrafacial?', 'Cleaner pores, smoother texture, more even tone, hydrated and glowing skin, and no downtime. Small studies also found fewer fine lines and less pigmentation after a series.'),
        ('Is hydrafacial good for acne?', 'It can help mild to moderate acne and blackheads. A 2022 study of 20 adults found six treatments improved skin. Cystic acne needs a dermatologist.'),
        ('What are the side effects of a hydrafacial?', 'Usually mild: light pressure from the wand, some redness or tightness, and sometimes a few breakouts. Avoid it during a rosacea flare.'),
        ('How long do hydrafacial results last?', 'The glow shows right away. Longer changes in pores and tone build up over a series of sessions, usually 2 to 4 weeks apart.'),
        ('How often should I get a hydrafacial?', 'It depends on your skin. Suggested gaps range from every 2 weeks to every 4 weeks.'),
        ('Is hydrafacial good for dry skin?', 'Yes. The serum step adds moisture, so dry skin looks plumper and brighter.'),
        ('Can I get a hydrafacial during pregnancy?', 'Ask your doctor first, as there is not enough research to confirm it is safe in pregnancy.'),
        ('How much does a hydrafacial cost in India?', 'Usually Rs 1,500 to Rs 10,000 per session, depending on the city and clinic.'),
    ],
    sources=[
        f'<a href="{HL_HF}" {S}>What Is a HydraFacial?</a> (Healthline, medically reviewed): steps, benefits, 2008 study, side effects, who should avoid it',
        f'<a href="{DS2008}" {S}>Hydradermabrasion for facial rejuvenation</a> (Dermatologic Surgery, 2008): 20 women, six sessions',
        f'<a href="{JCAD}" {S}>HydraFacial Clarifying Treatment Series in Active Acne Vulgaris</a> (J Clin Aesthet Dermatol, December 2022)',
        f'<a href="{LCOCT}" {S}>Hydradermabrasion seen with LC-OCT imaging</a> (2024, PMC): 8 volunteers',
        'Hydrafacial price in India (Pulse guide): Rs 1,500&ndash;10,000 per session',
        'Pulse aesthetics product pages: Hydrafrac',
    ],
    disclaimer='This guide is general information, not medical advice. Hydrafacial is a cosmetic treatment; results vary from person to person.',
    related=[
        rel('blog-hydrafacial-machine-price-india.html', 'Hydrafacial Machine Price', 'Hydrafacial Machine Price'),
        rel('blog-laser-hair-removal-side-effects.html', 'Laser Hair Removal Side Effects', 'Laser Hair Removal Side Effects'),
        rel('blog-co2-laser-treatment-cost-india.html', 'CO2 Laser Treatment Cost', 'CO2 Laser Treatment Cost'),
        rel('blog-laser-hair-removal-machine-price-india.html', 'Laser Hair Removal Machine Price', 'Laser Hair Removal Machine Price'),
    ],
    cta_t='Adding hydrafacial to your clinic?',
    cta_p='Get a quote or 48-hour demo for the Pulse Hydrafrac.',
)

# ---------------------------------------------------------------- WHEELCHAIR PARTS
WC = dict(date_iso='2026-09-14', date_txt='September 14, 2026',
    file='blog-wheelchair-parts-names.html', banner='Wheelchair Parts',
    topic='Wheelchair Parts',
    title='Wheelchair Parts: Names and Functions | Pulse',
    desc='Wheelchair parts names and uses: frame, seat, backrest, armrest, footrest, push rims, castors, brakes, plus electric motor, battery and joystick.',
    h1='Wheelchair Parts: Names and What Each Part Does',
    deck='Knowing the parts of a wheelchair helps you choose one, fix one and order the right spare part. Here are the manual and electric wheelchair parts, with their uses.',
    cat='Mobility', cat_url='/rehabilitation.html',
    mid='Choosing a wheelchair or electric wheelchair?',
    snippet=('The main <strong>parts of a wheelchair</strong> are the <strong>frame, seat and cushion, backrest, armrests, footrests, push handles, rear wheels with push rims, front castor wheels and brakes</strong>. '
             'The WHO wheelchair guidelines label these parts in their figure. '
             'An <strong>electric wheelchair</strong> adds motors, a battery, a joystick controller and electromagnetic brakes.'),
    body=f'''  <h2 id="parts-of-a-manual-wheelchair">Parts of a Manual Wheelchair</h2>
  <p>The WHO&rsquo;s 2008 manual wheelchair guidelines show a labelled figure of the common parts. The UK Spinal Injuries Association explains what each one does. Together:</p>
  {table(['Part', 'What it does'], [
        ['Frame', 'The main body. A folding frame has an X-shaped cross brace so the chair folds in half; a rigid frame does not fold'],
        ['Seat', 'Where the user sits. It can be a sling (fabric) or solid seat'],
        ['Cushion', 'Sits on the seat for comfort and to protect the skin. It should be removable and easy to clean'],
        ['Backrest', 'Supports the back. Fabric is standard; adjustable or moulded backs give more support'],
        ['Armrests', 'Support the arms. They can be removed or flipped back to help with standing or transfers'],
        ['Push handles', 'Let a helper push the chair'],
        ['Rear wheels', 'The large main wheels, usually 24 inches on adult manual chairs'],
        ['Push rims (hand rims)', 'The rings on the rear wheels that the user grips to move the chair'],
        ['Tyres', 'Solid tyres need less care; air-filled tyres ride softer but can puncture'],
        ['Castor wheels', 'Small front wheels that swivel to steer'],
        ['Footrests (footplates)', 'Support the feet. They may flip up or swing away'],
        ['Calf strap', 'Stops the feet from slipping back off the footplate'],
        ['Brakes', 'Lock the rear wheels. They should stop the chair sliding on a slope'],
        ['Side guards', 'Keep legs in place and clothes away from the wheels'],
  ])}
<!--MID-->

  <h2 id="parts-of-an-electric-wheelchair">Parts of an Electric Wheelchair</h2>
  <p>An electric wheelchair has most of the parts above, plus a drive system. On Pulse electric wheelchairs, from the 2026 catalogue:</p>
  {table(['Part', 'What it does', 'Example (Pulse catalogue)'], [
        ['Motors', 'Turn the rear wheels; one motor per side', 'Two brushed motors, 150 W or 250 W each'],
        ['Battery', 'Powers the motors', 'Lithium-ion 24V, 6Ah to 20Ah'],
        ['Charger', 'Recharges the battery', 'Up to 6 hours for a full charge'],
        ['Joystick controller', 'Steers and sets speed', 'Joystick control, top speed 6 km/h'],
        ['Electromagnetic brakes', 'Lock the wheels when you let go of the joystick', 'Fitted on all models'],
        ['Puncture-free tyres', 'No flat tyres on rough roads', 'On models such as SlimFold and UltraLight'],
        ['Freewheel lever', 'Lets a helper push the chair by hand if the battery is flat', 'Check your model&rsquo;s manual'],
  ])}
  <p>See {A('/blog-electric-wheelchair-price-india.html', 'electric wheelchair price in India')} to compare models.</p>

  <h2 id="wheelchair-spare-parts">Wheelchair Spare Parts That Wear Out First</h2>
  <p>Some parts wear out with daily use. We suggest checking these every month and replacing them early:</p>
  <ul>
    <li><strong>Tyres and tubes:</strong> air-filled tyres puncture; solid tyres crack with age.</li>
    <li><strong>Castor wheels and bearings:</strong> wobbling or noise means the bearings need care.</li>
    <li><strong>Brake pads and levers:</strong> brakes slip as tyres wear down.</li>
    <li><strong>Seat and back fabric:</strong> sags or tears over time.</li>
    <li><strong>Cushion:</strong> flattens and stops protecting the skin.</li>
    <li><strong>Battery (electric):</strong> holds less charge over the years.</li>
    <li><strong>Seat belt:</strong> straps and buckles fray.</li>
  </ul>

  <h2 id="pulse-wheelchair-parts-compared">Wheelchair Parts Compared: Three Pulse Models</h2>
  <p>Parts change a lot between models. From the Pulse 2026 catalogue:</p>
  {table(['Part', 'UltraLight', 'SlimFold', 'HeavyDuty'], [
        ['Frame', 'Aluminium', 'Steel', 'Steel'],
        ['Weight (without battery)', '19 kg', '25 kg', '36 kg'],
        ['Battery', '24V 10Ah, removable', '24V 6Ah x 2', '24V 20Ah'],
        ['Motors', '250 W x 2', '150 W x 2', '250 W x 2'],
        ['Front / rear wheels', '7" / 11", puncture-free', '7.5" / 11.5", puncture-free', '10" / 16"'],
        ['Max user weight', '120 kg', '120 kg', '140 kg'],
  ])}
  <p>A lighter aluminium frame is easier to lift into a car. Bigger wheels and a larger battery suit heavier users and rougher roads.</p>

  <h2 id="folding-vs-rigid-frame">Folding Frame vs Rigid Frame</h2>
  <p>The Spinal Injuries Association says a <strong>rigid frame</strong> is often recommended for full-time, active users. A <strong>folding frame</strong> is often recommended for part-time users, because it folds in half to fit in a car boot. Many electric wheelchairs, such as the Pulse {A('/rehabilitation/xtrion/', 'SlimFold')}, use an X-fold frame too.</p>

  <h2 id="choosing-parts">How Parts Affect Comfort and Safety</h2>
  <ul>
    <li><strong>Seat width:</strong> too wide and the user leans; too narrow and it rubs. See our {A('/blog-wheelchair-size-guide-measure.html', 'wheelchair size guide')}.</li>
    <li><strong>Castor size:</strong> small castors turn easily but catch in holes; larger ones handle rough ground better.</li>
    <li><strong>Armrests:</strong> removable or flip-back arms make transfers easier. See {A('/blog-bed-to-wheelchair-transfer.html', 'bed to wheelchair transfer')}.</li>
    <li><strong>Footrest angle:</strong> affects knee position and how much space the chair needs to turn.</li>
  </ul>

  <h2 id="pulse-wheelchairs">Pulse Wheelchairs</h2>
  <p>Pulse supplies manual hospital wheelchairs and 11 electric wheelchair models under the Pulse Motion range, backed by 96-hour service. See the {A('/rehabilitation.html', 'electric wheelchair range')}.</p>''',
    facts=[
        'Main parts: frame, seat, cushion, backrest, armrests, footrests, push handles, rear wheels with push rims, castors and brakes.',
        'The WHO 2008 guidelines label these parts in a figure.',
        'Electric wheelchairs add motors, a battery, a joystick controller and electromagnetic brakes.',
        'Pulse electric wheelchairs use lithium-ion 24V batteries and two motors of 150 W or 250 W.',
        'Check tyres, castor bearings, brakes, seat fabric, cushions and batteries monthly (we suggest).',
    ],
    faqs=[
        ('What are the parts of a wheelchair?', 'Frame, seat, cushion, backrest, armrests, footrests, push handles, rear wheels with push rims, front castor wheels and brakes. Electric wheelchairs add motors, a battery and a joystick.'),
        ('What are the parts of an electric wheelchair?', 'The frame, seat and wheels of a manual chair, plus two motors, a battery, a charger, a joystick controller and electromagnetic brakes.'),
        ('What is the push rim on a wheelchair?', 'The ring on each rear wheel that the user grips to move the chair. It is also called the hand rim.'),
        ('What are castor wheels on a wheelchair?', 'The small front wheels that swivel to steer. Larger castors handle rough ground better.'),
        ('Which wheelchair parts need replacing most often?', 'Parts that wear with daily use: tyres and tubes, castor bearings, brake parts, seat and back fabric, cushions, seat belts and, in electric chairs, the battery.'),
        ('What battery does an electric wheelchair use?', 'Pulse electric wheelchairs use lithium-ion 24V batteries, from 6Ah to 20Ah, and charge in up to 6 hours.'),
        ('What is the difference between a folding and rigid wheelchair frame?', 'A folding frame has an X-shaped brace and folds in half for travel. A rigid frame does not fold and is often chosen by full-time, active users.'),
        ('Where can I get wheelchair spare parts?', 'From the maker or supplier of your model, so the parts fit. Pulse backs its wheelchairs with 96-hour service.'),
    ],
    sources=[
        f'<a href="{WHO_WC}" {S}>Guidelines on the provision of manual wheelchairs in less resourced settings</a> (World Health Organization, 2008): labelled wheelchair parts',
        f'<a href="{SIA}" {S}>Manual Wheelchair Parts information sheet</a> (Spinal Injuries Association, UK, reviewed July 2025): what each part does',
        f'<a href="{WHO_WSTP}" {S}>Wheelchair Service Training Package: Basic level</a> (World Health Organization)',
        'Pulse Electric Wheelchairs Catalogue 2026: motors, batteries, charging, brakes and tyres',
    ],
    disclaimer='Wheelchair choice and fitting should be done with a physiotherapist or trained wheelchair provider.',
    related=[
        rel('blog-wheelchair-size-guide-measure.html', 'Wheelchair Size Guide', 'Wheelchair Size Guide'),
        rel('blog-bed-to-wheelchair-transfer.html', 'Bed to Wheelchair Transfer', 'Bed to Wheelchair Transfer'),
        rel('blog-electric-wheelchair-price-india.html', 'Electric Wheelchair Price', 'Electric Wheelchair Price in India'),
        rel('blog-electric-wheelchair-battery-care.html', 'Electric Wheelchair Battery Care', 'Electric Wheelchair Battery Care'),
    ],
    cta_t='Looking for a wheelchair or spare parts?',
    cta_p='Get a quote or demo for Pulse electric wheelchairs.',
)

GUIDES += [LHR, HF, WC]
