SP_AS = 'https://www.statpearls.com/point-of-care/25577'
SP_SAS = 'https://www.statpearls.com/point-of-care/29763'
IM_SU = 'https://m.indiamart.com/impcat/portable-suction-unit.html'
MAYO_HB = 'https://www.mayoclinic.org/tests-procedures/hyperbaric-oxygen-therapy/about/pac-20394360'
HH_HB = 'https://www.health.harvard.edu/staying-healthy/hyperbaric-oxygen-therapy-evidence-based-uses-and-unproven-claims'
YH_HB = 'https://www.yashodahospitals.com/procedure-cost/hyperbaric-oxygen-therapy-cost-in-india/'
MC_HB = 'https://www.manipalcigna.com/cost-of-treatment/hyperbaric-oxygen-therapy-cost-in-india'
CC_BP = 'https://my.clevelandclinic.org/health/treatments/24970-bipap'
BF_BP = 'https://www.bajajfinserv.in/bipap-machine'
OT_BP = 'https://www.oxygentimes.com/cpap-bipap/bipap'

VENT = A('/critical-care/icu-ventilator/', 'Pulse ICU ventilator')
CART = A('/hospital-setup/crash-cart/', 'Pulse crash cart')
MON5 = A('/critical-care/5-para-patient-monitor/', '5-para patient monitor')
MON7 = A('/critical-care/7-para-patient-monitor/', '7-para patient monitor')
EQ = 'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ICU ventilators, patient monitors and crash carts.'
BRAND = 'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer of ICU ventilators, patient monitors and hospital equipment.'
DISC = 'This guide is general information, not medical advice. Treatment and equipment settings must be decided by a qualified doctor or trained staff.'
PRICE_NOTE = 'Prices are listed seller prices seen on the date given and change often. They are not Pulse prices or quotes.'

# ================================================================ SUCTION
SU = dict(file='blog-suction-machine-uses-types-price.html', banner='Suction Machine',
    date_iso='2026-12-18', date_txt='December 18, 2026', topic='Suction Machine: Uses, Types and Price',
    title='Suction Machine: Uses, Types and Price in India | Pulse',
    desc='What a medical suction machine does, manual vs portable vs wall suction, safe suction pressures for adults and children, and current price ranges in India.',
    h1='Suction Machine: Uses, Types, Safe Pressure and Price in India',
    deck='A suction machine clears mucus, blood and fluid from the airway when a patient cannot cough it out. Here is how it works, which type fits where, and what it costs.',
    cat='Critical Care', cat_url='/critical-care.html', mid='Setting up an ICU or emergency room?',
    snippet=('A <strong>medical suction machine</strong> uses negative pressure to remove mucus, blood or vomit from the mouth, nose, throat or an artificial airway such as a tracheostomy tube. '
             'StatPearls gives suction pressures of <strong>100 to 150 mmHg for adults</strong>, 100 to 120 for children, 80 to 100 for infants and 60 to 80 for newborns, with each pass lasting <strong>10 to 15 seconds</strong>. '
             'In India, IndiaMART listings on 18 December 2026 ranged from about <strong>Rs 650 for a manual hand unit</strong> to <strong>Rs 2,750&ndash;7,500 for most portable electric units</strong> and Rs 11,000&ndash;23,000 for larger ones. ' + BRAND),
    body=f'''  <h2 id="at-a-glance">Suction Machine at a Glance</h2>
  {table(['Type', 'Typical use', 'Listed price (IndiaMART, 18 Dec 2026)'], [
        ['Manual hand or foot suction', 'Ambulance, home back-up, power cuts', 'Rs 650 to 1,799'],
        ['Portable electric (table-top)', 'Wards, clinics, home care', 'Rs 2,750 to 7,500 (most listings)'],
        ['Higher-capacity portable / AC-DC', 'ICU, emergency, transport', 'Rs 11,000 to 16,500'],
        ['Battery-operated unit', 'Transport, field use', 'About Rs 14,500 (one listing)'],
        ['Wall-mounted suction regulator', 'Hospitals with central vacuum pipeline', 'Rs 1,950 to 2,240 (unit only)'],
        ['Large-jar dental / surgical unit', 'Dental chairs, operation theatres', 'About Rs 23,000 (one listing)'],
  ])}
  <p>{PRICE_NOTE}</p>

  <h2 id="what-is">What Is a Suction Machine?</h2>
  <p>A suction machine (also called a suction apparatus or aspirator) has a vacuum pump, a pressure gauge with a control knob, tubing, and a collection jar. A catheter or a rigid tip is attached to the tubing and placed in the mouth, nose or airway. When suction is applied, secretions are pulled into the jar.</p>
  <p>StatPearls lists the main reasons for airway suctioning:</p>
  <ul>
    <li>Patients with an <strong>artificial airway</strong> such as an endotracheal tube or tracheostomy tube.</li>
    <li>Reduced consciousness or sedation that weakens the cough.</li>
    <li>Nerve and muscle diseases or low muscle tone.</li>
    <li>Large amounts of secretions the patient cannot clear, including in infants and children.</li>
    <li>Visible aspiration, or secretions that coughing and repositioning do not clear.</li>
    <li>Collecting a sample for laboratory tests.</li>
  </ul>
<!--MID-->

  <h2 id="types">Types of Suction Machines</h2>
  <ul>
    <li><strong>Manual suction:</strong> a hand or foot pump. No power needed, so useful as a back-up and in ambulances. Lower vacuum and small jars.</li>
    <li><strong>Portable electric suction:</strong> the most common type in wards, clinics and homes. Many listings show a maximum vacuum of about 560 to 750 mmHg, 1 to 2 litre jars and flow of 15 to 20 litres a minute.</li>
    <li><strong>Battery or AC-DC suction:</strong> keeps working during transport or power cuts.</li>
    <li><strong>Wall (central) suction:</strong> hospitals with a medical gas pipeline have vacuum points at each bed; a regulator with a gauge and jar is fitted to the wall outlet. See {A('/blog-medical-gas-pipeline-cost-india.html', 'medical gas pipeline cost')}.</li>
  </ul>
  <p>StatPearls notes the vacuum source can be wall-mounted or portable. A <strong>Yankauer</strong> (rigid) tip is used for the mouth and throat, and flexible catheters for the nose and windpipe.</p>

  <h2 id="pressure">Safe Suction Pressure</h2>
  {table(['Patient', 'Suction pressure (StatPearls)'], [
        ['Adults', '100 to 150 mmHg'], ['Children', '100 to 120 mmHg'], ['Infants', '80 to 100 mmHg'], ['Newborns', '60 to 80 mmHg'],
  ])}
  <ul>
    <li>Each suction pass lasts <strong>10 to 15 seconds</strong>, with suction applied only while pulling the catheter out.</li>
    <li>Allow at least <strong>60 seconds</strong> of re-oxygenation between passes.</li>
    <li>The catheter should be no wider than <strong>half the diameter</strong> of the artificial airway.</li>
    <li>For airway suctioning, StatPearls advises giving 100% oxygen first, because suction can drop oxygen levels sharply.</li>
  </ul>
  <p>A machine that can reach 700 mmHg must be turned down for airway use. We suggest setting the pressure with the tubing blocked before each use, and following your hospital&rsquo;s protocol.</p>

  <h2 id="risks">Risks of Suctioning</h2>
  <p>StatPearls lists injury and bleeding of the airway lining, bronchospasm and laryngospasm, coughing, gagging and vomiting, pain and anxiety, a slow heart rate from vagal stimulation, low oxygen, infection, and accidental removal of a tracheostomy tube. Watching oxygen saturation and heart rate on a monitor during suctioning helps catch problems early; see {A('/blog-spo2-normal-range.html', 'SpO2 normal range')}.</p>

  <h2 id="open-closed">Open vs Closed Suction on a Ventilator</h2>
  <p>With <strong>open suction</strong>, the patient is briefly disconnected from the ventilator. With <strong>closed (in-line) suction</strong>, a catheter sits inside the circuit, so suctioning happens without disconnecting. StatPearls says closed systems are generally linked to better oxygenation, though some studies found no major difference. See {A('/blog-ventilator-circuit.html', 'ventilator circuit')} and {A('/blog-ventilator-associated-pneumonia-vap.html', 'VAP prevention')}.</p>

  <h2 id="buying">How to Choose a Suction Machine</h2>
  <ul>
    <li><strong>Where it will be used:</strong> home and wards suit a portable electric unit; ambulances need manual or battery back-up; ICUs with pipelines use wall suction plus a portable unit for transport.</li>
    <li><strong>Adjustable pressure with a clear gauge</strong>, so it can be set for adults, children or newborns.</li>
    <li><strong>Overflow protection and a bacterial filter</strong> to protect the pump.</li>
    <li><strong>Jar size</strong> to match the volume of secretions.</li>
    <li><strong>Service and spare jars, tubing and filters</strong> available locally.</li>
  </ul>
  <p>We suggest a home user gets training from the hospital team before discharge.</p>

  <h2 id="for-hospitals">For Hospitals and ICUs</h2>
  <p>A suction machine sits beside the ventilator, monitor and crash cart in every ICU and emergency bay. Pulse supplies the {VENT}, the {MON7} and the {CART}. For a full list, see {A('/blog-icu-setup-cost-india.html', 'ICU setup cost')}.</p>''',
    facts=['A medical suction machine uses negative pressure to remove mucus, blood or vomit from the airway.',
           'StatPearls gives suction pressures of 100 to 150 mmHg for adults, 100 to 120 for children, 80 to 100 for infants and 60 to 80 for newborns.',
           'Each suction pass lasts 10 to 15 seconds, with at least 60 seconds of re-oxygenation between passes.',
           'IndiaMART listings on 18 December 2026 ranged from about Rs 650 for manual units to Rs 2,750 to 7,500 for most portable electric units.',
           EQ],
    faqs=[('What is a suction machine used for?', 'To remove mucus, blood, vomit or other fluid from the mouth, nose, throat or an artificial airway when a patient cannot clear it by coughing.'),
          ('What are the types of suction machines?', 'Manual hand or foot units, portable electric units, battery or AC-DC units, and wall (central) suction fitted to a hospital vacuum pipeline.'),
          ('What is the price of a suction machine in India?', 'IndiaMART listings on 18 December 2026 ranged from about Rs 650 for manual units, Rs 2,750 to 7,500 for most portable electric units, and Rs 11,000 to 23,000 for larger units. Prices change often.'),
          ('What is the price of a portable suction machine?', 'Most portable electric listings on IndiaMART on 18 December 2026 were between Rs 2,750 and Rs 7,500, with higher-capacity units at Rs 11,000 to 16,500.'),
          ('What suction pressure is used for adults?', 'StatPearls gives 100 to 150 mmHg for adults.'),
          ('What suction pressure is used for children and newborns?', 'StatPearls gives 100 to 120 mmHg for children, 80 to 100 for infants and 60 to 80 for newborns.'),
          ('How long should each suction pass last?', '10 to 15 seconds, with suction applied only while withdrawing the catheter, and at least 60 seconds of re-oxygenation between passes.'),
          ('What size suction catheter should be used?', 'The catheter should be no wider than half the diameter of the artificial airway.'),
          ('What is a Yankauer suction tip?', 'A rigid suction tip used to clear the mouth and throat. Flexible catheters are used for the nose and windpipe.'),
          ('What are the risks of suctioning?', 'Airway injury and bleeding, bronchospasm, coughing or vomiting, pain, a slow heart rate, low oxygen, infection and accidental tube removal.'),
          ('Can a suction machine be used at home?', 'Yes, portable units are used at home, for example for tracheostomy care. We suggest training from the hospital team before discharge.'),
          ('What is the difference between open and closed suction?', 'Open suction briefly disconnects the patient from the ventilator; closed in-line suction does not. Closed systems are generally linked to better oxygenation.'),
          ('What is wall suction?', 'Suction from a hospital central vacuum pipeline, used through a regulator, gauge and jar fitted to the wall outlet at each bed.'),
          ('Which equipment is used with a suction machine in an ICU?', 'A ventilator, patient monitor and crash cart. ' + EQ)],
    sources=[f'<a href="{SP_SAS}" {S}>Surgical Airway Suctioning</a> (StatPearls, editor Brian M. Fitzgerald, updated 22 April 2025)',
             f'<a href="{SP_AS}" {S}>Airway Suctioning</a> (StatPearls)',
             f'<a href="{IM_SU}" {S}>Portable Suction Unit listings</a> (IndiaMART, viewed 18 December 2026)'],
    disclaimer=DISC,
    related=[rel('blog-crash-cart-price-india.html', 'Crash Cart Price', 'Crash Cart: Contents and Price'),
             rel('blog-patient-on-ventilator.html', 'Patient on Ventilator', 'Patient on Ventilator'),
             rel('blog-ventilator-associated-pneumonia-vap.html', 'Ventilator-Associated Pneumonia', 'Ventilator-Associated Pneumonia'),
             rel('blog-icu-setup-cost-india.html', 'ICU Setup Cost', 'ICU Setup Cost in India')],
    cta_t='Setting up an ICU or emergency room?', cta_p='Get a quote for Pulse ICU ventilators, patient monitors and crash carts.')

# ================================================================ HBOT
HB = dict(file='blog-hyperbaric-oxygen-therapy.html', banner='Hyperbaric Oxygen Therapy',
    date_iso='2026-12-18', date_txt='December 18, 2026', topic='Hyperbaric Oxygen Therapy (HBOT)',
    title='Hyperbaric Oxygen Therapy: Uses, Cost in India | Pulse',
    desc='What hyperbaric oxygen therapy (HBOT) is, approved uses, unproven claims, side effects, how many sessions you need and the cost per session in India.',
    h1='Hyperbaric Oxygen Therapy (HBOT): Uses, Risks and Cost in India',
    deck='In HBOT you breathe pure oxygen inside a pressurised chamber. It is a proven treatment for some serious conditions, and heavily promoted for others. Here is what the evidence says.',
    cat='Critical Care', cat_url='/critical-care.html', mid='Planning critical care services?',
    snippet=('<strong>Hyperbaric oxygen therapy (HBOT)</strong> means breathing <strong>100% oxygen</strong> in a chamber where air pressure is raised to about <strong>2 to 3 times normal</strong>. '
             'It is approved for conditions such as decompression sickness, carbon monoxide poisoning, non-healing diabetic foot ulcers, gas gangrene and radiation injury. '
             'A session lasts about <strong>90 minutes to 2 hours</strong>. In India, hospital pages put the cost at roughly <strong>Rs 2,500 to Rs 20,000 per session</strong>, and many patients need 20 to 40 sessions. ' + BRAND),
    body=f'''  <h2 id="at-a-glance">HBOT at a Glance</h2>
  {table(['', 'Details'], [
        ['What you breathe', '100% oxygen'],
        ['Chamber pressure', 'About 2 to 3 times normal air pressure'],
        ['Session length', 'About 90 minutes to 2 hours'],
        ['Number of sessions', 'A few for carbon monoxide poisoning; 40 or more for non-healing wounds'],
        ['Cost per session in India', 'About Rs 2,500 to 20,000 (Yashoda Hospitals); average about Rs 6,000 (ManipalCigna)'],
  ])}

  <h2 id="what-is">What Is Hyperbaric Oxygen Therapy?</h2>
  <p>Normal air is about 21% oxygen. In HBOT, the patient breathes pure oxygen while the chamber pressure is raised. Harvard Health explains that the higher pressure helps the lungs take in more oxygen and the blood carry more of it to the tissues. Mayo Clinic says this removes trapped gas bubbles, helps new blood vessels and tissue grow, and supports the immune system.</p>
  <p>There are two kinds of chamber:</p>
  <ul>
    <li><strong>Monoplace:</strong> one person lies on a bed that slides into a clear tube filled with oxygen.</li>
    <li><strong>Multiplace:</strong> a pressurised room for several people, each breathing oxygen through a mask or hood.</li>
  </ul>
  <p>Mayo Clinic says both give the same treatment effect.</p>
<!--MID-->

  <h2 id="uses">What HBOT Is Approved For</h2>
  <p>Harvard Health lists these US FDA-approved uses:</p>
  <ul>
    <li>Decompression sickness in divers, and air or gas bubbles in blood vessels.</li>
    <li>Carbon monoxide poisoning.</li>
    <li>Hard-to-heal wounds such as diabetic foot ulcers.</li>
    <li>Gas gangrene and some severe infections.</li>
    <li>Severe, large burns, and frostbite.</li>
    <li>Radiation damage after cancer treatment.</li>
    <li>Sudden, unexplained hearing loss.</li>
    <li>Severe anaemia when blood transfusion cannot be used.</li>
  </ul>
  <p>Mayo Clinic adds crush injuries, skin grafts and flaps at risk, brain abscess and sudden vision loss from blocked retinal blood flow.</p>

  <h2 id="unproven">Unproven Claims</h2>
  <p>HBOT is often advertised for other problems. Harvard Health says the US FDA has <strong>not</strong> approved it for Alzheimer&rsquo;s disease, autism, cancer or Lyme disease. We suggest asking for the evidence, and a doctor&rsquo;s referral, before paying for HBOT for any condition not on the approved list.</p>

  <h2 id="session">What Happens in a Session</h2>
  <ul>
    <li>You change into a hospital-approved gown. Lighters, battery devices that heat up, and hair or skin products such as lotion or lip balm are not allowed, because of the fire risk.</li>
    <li>As pressure rises, your ears feel full, like landing in a plane. Staff teach you to swallow or yawn to clear them.</li>
    <li>A session lasts about 90 minutes to 2 hours, with staff watching throughout.</li>
    <li>Afterwards, staff check your ears, blood pressure and pulse. You may feel tired or hungry.</li>
  </ul>

  <h2 id="risks">Side Effects and Risks</h2>
  <p>Mayo Clinic says HBOT is generally safe and most side effects are mild and short-lived, but risk rises with longer and repeated courses:</p>
  <ul>
    <li>Ear pain and middle ear injury, including eardrum rupture.</li>
    <li>Sinus pain and nosebleeds.</li>
    <li>Temporary vision changes; cataracts after long courses.</li>
    <li>Low blood sugar in people with diabetes on insulin.</li>
    <li>Rarely, lung collapse or seizures from too much oxygen.</li>
    <li>Claustrophobia, and fire risk in an oxygen-rich chamber.</li>
  </ul>
  <p>Harvard Health notes the FDA recommends HBOT only at an accredited facility because of these risks.</p>

  <h2 id="cost">HBOT Cost in India</h2>
  {table(['Chamber type', 'Cost per session (Yashoda Hospitals)'], [
        ['Soft / portable chamber', 'Rs 2,500 to 7,000'], ['Mild HBOT', 'Rs 3,000 to 8,000'],
        ['Monoplace (medical-grade)', 'Rs 8,000 to 15,000'], ['Multiplace (medical-grade)', 'Rs 10,000 to 20,000'],
  ])}
  <ul>
    <li>ManipalCigna gives an indicative average of about <strong>Rs 6,000</strong> per session: about Rs 10,000 in tier 1 cities and Rs 5,000 in tier 2 cities.</li>
    <li>Yashoda Hospitals says most patients need about <strong>20 to 40 sessions</strong>, so a full course can run into lakhs.</li>
    <li>Insurance cover depends on the policy, and on whether it is billed as inpatient, outpatient or day care.</li>
  </ul>
  <p>Soft and &ldquo;mild&rdquo; chambers use lower pressure than medical-grade chambers. We suggest checking which chamber and pressure your doctor has prescribed before comparing prices.</p>

  <h2 id="related-care">Related Critical Care</h2>
  <p>Patients with carbon monoxide poisoning or severe infection often need ICU care alongside HBOT. For oxygen levels, see {A('/blog-spo2-normal-range.html', 'SpO2 normal range')}; for breathing support, see {A('/blog-non-invasive-ventilation-niv.html', 'non-invasive ventilation')} and {A('/blog-patient-on-ventilator.html', 'patient on ventilator')}. Pulse supplies the {VENT} and the {MON5} used in ICUs.</p>''',
    facts=['Hyperbaric oxygen therapy means breathing 100% oxygen in a chamber pressurised to about 2 to 3 times normal air pressure.',
           'Approved uses include decompression sickness, carbon monoxide poisoning, non-healing diabetic foot ulcers, gas gangrene and radiation injury.',
           'The US FDA has not approved HBOT for Alzheimer disease, autism, cancer or Lyme disease.',
           'HBOT costs about Rs 2,500 to 20,000 per session in India, and many patients need 20 to 40 sessions.',
           EQ],
    faqs=[('What is hyperbaric oxygen therapy?', 'Breathing 100% oxygen in a chamber where air pressure is raised to about 2 to 3 times normal, so more oxygen reaches the tissues.'),
          ('What is HBOT used for?', 'Approved uses include decompression sickness, gas bubbles in blood vessels, carbon monoxide poisoning, non-healing diabetic foot ulcers, gas gangrene, severe burns, radiation injury and sudden hearing loss.'),
          ('What is the cost of hyperbaric oxygen therapy in India?', 'Yashoda Hospitals gives about Rs 2,500 to 20,000 per session depending on chamber type. ManipalCigna gives an average of about Rs 6,000.'),
          ('How many HBOT sessions are needed?', 'It depends on the condition. Carbon monoxide poisoning may need a few sessions; non-healing wounds may need 40 or more. Many patients need 20 to 40.'),
          ('How long is an HBOT session?', 'About 90 minutes to 2 hours.'),
          ('Is hyperbaric oxygen therapy safe?', 'Mayo Clinic says it is generally safe, with mostly mild, short-lived side effects. Risk rises with longer and repeated courses.'),
          ('What are the side effects of HBOT?', 'Ear and sinus pain, eardrum injury, temporary vision changes, low blood sugar in insulin users, claustrophobia and, rarely, lung collapse or seizures.'),
          ('Does HBOT work for autism or cancer?', 'Harvard Health says the US FDA has not approved HBOT for autism, cancer, Alzheimer disease or Lyme disease.'),
          ('What is the difference between monoplace and multiplace chambers?', 'A monoplace chamber treats one person lying in a clear tube; a multiplace chamber is a room for several people breathing oxygen through masks or hoods.'),
          ('What is mild HBOT?', 'Treatment in a soft or lower-pressure chamber. It is cheaper, about Rs 3,000 to 8,000 per session, but uses lower pressure than medical-grade chambers.'),
          ('Does HBOT help diabetic foot ulcers?', 'Non-healing wounds such as diabetic foot ulcers are an approved use, usually alongside standard wound care.'),
          ('Why does my ear hurt during HBOT?', 'Rising pressure squeezes the middle ear, like landing in a plane. Swallowing or yawning helps clear it.'),
          ('Is HBOT covered by insurance in India?', 'It depends on the policy terms, sub-limits and whether it is billed as inpatient, outpatient or day care.'),
          ('Which equipment supports critical care patients alongside HBOT?', 'ICU ventilators and patient monitors. ' + EQ)],
    sources=[f'<a href="{MAYO_HB}" {S}>Hyperbaric oxygen therapy</a> (Mayo Clinic, published 6 December 2024)',
             f'<a href="{HH_HB}" {S}>Hyperbaric oxygen therapy: Evidence-based uses and unproven claims</a> (Harvard Health Publishing, 9 December 2024)',
             f'<a href="{YH_HB}" {S}>Hyperbaric Oxygen Therapy Cost in India</a> (Yashoda Hospitals, modified 12 October 2026)',
             f'<a href="{MC_HB}" {S}>Hyperbaric Oxygen Therapy Cost in India</a> (ManipalCigna Health Insurance, 2026)'],
    disclaimer=DISC,
    related=[rel('blog-spo2-normal-range.html', 'SpO2 Normal Range', 'SpO2 Normal Range'),
             rel('blog-non-invasive-ventilation-niv.html', 'Non-Invasive Ventilation', 'Non-Invasive Ventilation (NIV)'),
             rel('blog-patient-on-ventilator.html', 'Patient on Ventilator', 'Patient on Ventilator'),
             rel('blog-icu-charges-per-day-india.html', 'ICU Charges Per Day', 'ICU Charges Per Day in India')],
    cta_t='Planning critical care services?', cta_p='Get a quote for Pulse ICU ventilators and patient monitors.')

# ================================================================ BIPAP
BP = dict(file='blog-bipap-machine-price-india.html', banner='BiPAP Machine Price',
    date_iso='2026-12-18', date_txt='December 18, 2026', topic='BiPAP Machine Price in India',
    title='BiPAP Machine Price in India 2026: By Type and Mode | Pulse',
    desc='BiPAP machine price in India by type (S, ST, auto, AVAPS), what BiPAP does, BiPAP vs CPAP, who needs it, risks, and what to check before you buy or rent.',
    h1='BiPAP Machine Price in India 2026: Types, Uses and Buying Guide',
    deck='A BiPAP machine helps people breathe with two levels of air pressure through a mask. Prices in India run from about Rs 25,000 to over Rs 1 lakh depending on the mode. Here is what you get at each level.',
    cat='Critical Care', cat_url='/critical-care.html', mid='Need non-invasive ventilation in your ICU?',
    snippet=('A <strong>BiPAP machine</strong> costs about <strong>Rs 40,000 to Rs 70,000</strong> on average in India (Oxygen Times 2026 price list). '
             'Basic S-mode units start around <strong>Rs 25,000 to 35,000</strong>, ST machines with a backup breath rate cost about <strong>Rs 60,000 to 1.2 lakh</strong>, and volume-assured (AVAPS/VAPS) machines reach <strong>Rs 1 lakh or more</strong> (Bajaj Finserv, June 2026). '
             'BiPAP gives a higher pressure when you breathe in (IPAP) and a lower one when you breathe out (EPAP). ' + BRAND),
    body=f'''  <h2 id="at-a-glance">BiPAP Machine Price by Type</h2>
  {table(['Type', 'Best for', 'Price range (Bajaj Finserv, June 2026)'], [
        ['BiPAP S (spontaneous)', 'Sleep apnea not controlled by CPAP; no backup rate', 'Rs 35,000 to 70,000'],
        ['Fixed BiPAP', 'Stable conditions with set pressures', 'Rs 40,000 to 80,000'],
        ['Auto BiPAP', 'Pressure needs that change through the night', 'Rs 55,000 to 1,10,000'],
        ['BiPAP ST (spontaneous/timed)', 'COPD, neuromuscular disease, hypoventilation; has a backup rate', 'Rs 60,000 to 1,20,000'],
        ['AVAPS / VAPS (volume-assured)', 'Neuromuscular disease with changing breath size', 'Rs 1,00,000 to 2,50,000'],
  ])}
  <p>The same source also gives a lower entry band of Rs 25,000 to 40,000 for basic fixed and ST units. The Oxygen Times 2026 price list puts the <strong>average at Rs 40,000 to 70,000</strong>, with ST machines from about Rs 28,000 to 75,000 and VAPS machines from about Rs 45,000 to 1,05,000. Prices vary with brand, modes, humidifier and warranty. Listed prices change often; they are not Pulse prices.</p>

  <h2 id="what-is">What Is a BiPAP Machine?</h2>
  <p>BiPAP stands for <strong>bilevel positive airway pressure</strong>. Cleveland Clinic describes it as a non-invasive ventilation machine that delivers air through a face mask, with no tube in the throat. It gives:</p>
  <ul>
    <li><strong>IPAP</strong> (inhalation positive airway pressure): a higher pressure when you breathe in.</li>
    <li><strong>EPAP</strong> (exhalation positive airway pressure): a lower pressure when you breathe out.</li>
  </ul>
  <p>It is used when a person can breathe on their own but is not getting enough oxygen, or cannot get rid of carbon dioxide. The parts are the machine, mask, hose, filter and usually a humidifier. Oxygen Times lists a typical pressure range of 4 to 25 cm H2O.</p>
<!--MID-->

  <h2 id="modes">BiPAP Modes Explained</h2>
  <ul>
    <li><strong>S (spontaneous):</strong> the machine gives pressure support each time you breathe on your own.</li>
    <li><strong>T (timed):</strong> the machine delivers a set number of breaths a minute.</li>
    <li><strong>ST:</strong> responds to your own breaths, and also gives a minimum backup rate if you breathe too slowly.</li>
    <li><strong>Auto bilevel:</strong> adjusts IPAP and EPAP automatically through the night.</li>
    <li><strong>VAPS / AVAPS:</strong> adjusts pressure to aim for a target amount of ventilation.</li>
  </ul>

  <h2 id="who-needs">Who Needs a BiPAP Machine?</h2>
  <p>Cleveland Clinic lists heart failure, COPD, obstructive and central sleep apnea, and hypercapnic respiratory failure (carbon dioxide build-up). Bajaj Finserv adds obesity hypoventilation and neuromuscular disorders. Home use should start only after a chest physician or pulmonologist prescribes it and sets the pressures (titration).</p>

  <h2 id="vs-cpap">BiPAP vs CPAP</h2>
  {table(['', 'CPAP', 'BiPAP'], [
        ['Pressure', 'One constant pressure', 'Two pressures: higher in, lower out'],
        ['Main use', 'Most sleep apnea', 'COPD, CO2 build-up, people who cannot tolerate CPAP'],
        ['Backup breath rate', 'No', 'Yes, in ST and timed modes'],
  ])}
  <p>Cleveland Clinic says most people with sleep apnea use CPAP, and BiPAP is an option for those who cannot tolerate CPAP or are not improving on it. For hospital use, see {A('/blog-non-invasive-ventilation-niv.html', 'non-invasive ventilation (NIV): CPAP vs BiPAP')}.</p>

  <h2 id="risks">Risks and Side Effects</h2>
  <p>Cleveland Clinic lists mask discomfort, claustrophobia, low blood pressure, aspiration pneumonia and, rarely, lung injury from too much pressure. BiPAP cannot be used if the person is not breathing on their own, and it is not life support. Bajaj Finserv adds dry mouth or nose and bloating.</p>

  <h2 id="buying">What to Check Before You Buy</h2>
  <ul>
    <li><strong>The mode your doctor prescribed:</strong> S, ST or VAPS. A basic S machine will not help a patient who needs a backup rate.</li>
    <li><strong>Pressure range</strong> that covers your prescribed IPAP and EPAP.</li>
    <li><strong>Heated humidifier</strong> to reduce dryness.</li>
    <li><strong>Mask type and size:</strong> nasal or full face. The mask matters as much as the machine.</li>
    <li><strong>Data tracking</strong> so the doctor can check usage and leaks.</li>
    <li><strong>Local service centre and warranty;</strong> Oxygen Times listings mostly show 1 to 3 years.</li>
  </ul>
  <p><strong>Rent or buy?</strong> Bajaj Finserv notes that renting first is often preferred while pressures are being set and you are getting used to it, and buying is more cost-effective for long-term use. We suggest renting for the first few weeks if you are unsure.</p>

  <h2 id="care">Looking After a BiPAP Machine</h2>
  <p>Bajaj Finserv gives a simple upkeep routine. We have laid it out as a schedule:</p>
  {table(['How often', 'What to do'], [
        ['Every day', 'Wipe or rinse the mask and empty the humidifier; refill it with distilled water only.'],
        ['Every week', 'Wash the mask properly.'],
        ['Every month', 'Check the filters and tubing for dirt, tears or cracks.'],
        ['About every 6 months', 'Replace the humidifier chamber and filter.'],
        ['Once a year', 'Get the machine serviced.'],
  ])}
  <p><strong>How long does it last?</strong> The same source puts the typical life of a BiPAP machine in India at 5 to 7 years, and up to about 10 years for higher-end models that are serviced regularly. Signs it needs service or replacement: louder noise, weaker pressure, air leaks or repeated error messages.</p>

  <h2 id="for-hospitals">BiPAP in Hospitals and ICUs</h2>
  <p>In ICUs, non-invasive ventilation is often given with an ICU ventilator that has non-invasive modes, so the same machine can move to invasive ventilation if the patient gets worse. The {VENT} includes non-invasive modes for adults, children and newborns. See also {A('/blog-ventilator-modes-explained.html', 'ventilator modes explained')} and {A('/blog-icu-ventilator-price-india.html', 'ICU ventilator price')}.</p>''',
    facts=['BiPAP machines cost about Rs 40,000 to Rs 70,000 on average in India, per the Oxygen Times 2026 price list.',
           'Bajaj Finserv (June 2026) gives Rs 35,000 to 70,000 for BiPAP S, Rs 60,000 to 1.2 lakh for BiPAP ST and Rs 1 lakh to 2.5 lakh for AVAPS machines.',
           'BiPAP gives a higher pressure when breathing in (IPAP) and a lower pressure when breathing out (EPAP).',
           'BiPAP is used for COPD, sleep apnea, heart failure and carbon dioxide build-up.',
           EQ],
    faqs=[('What is the price of a BiPAP machine in India?', 'The Oxygen Times 2026 price list gives an average of Rs 40,000 to 70,000. Bajaj Finserv (June 2026) gives about Rs 35,000 for basic units up to Rs 2.5 lakh for volume-assured machines.'),
          ('What is the price of a BiPAP ST machine?', 'Bajaj Finserv gives Rs 60,000 to 1.2 lakh; Oxygen Times listings show ST machines from about Rs 28,000 to 75,000.'),
          ('What is the cheapest type of BiPAP machine?', 'Basic S-mode or fixed-pressure units, from about Rs 25,000 to 40,000.'),
          ('What is a BiPAP machine?', 'A bilevel positive airway pressure machine that gives a higher pressure when you breathe in and a lower one when you breathe out, through a mask.'),
          ('What is the difference between BiPAP and CPAP?', 'CPAP gives one constant pressure. BiPAP gives two pressures, higher on breathing in and lower on breathing out.'),
          ('Who needs a BiPAP machine?', 'People with COPD, sleep apnea not controlled by CPAP, heart failure, obesity hypoventilation, neuromuscular disease or carbon dioxide build-up.'),
          ('What is IPAP and EPAP?', 'IPAP is the higher pressure while breathing in; EPAP is the lower pressure while breathing out.'),
          ('What is the difference between BiPAP S and ST?', 'S mode supports your own breaths. ST mode also gives a backup breath rate if you breathe too slowly.'),
          ('What is AVAPS or VAPS?', 'A mode that adjusts pressure to aim for a target amount of ventilation, used mainly in neuromuscular disease.'),
          ('Should I rent or buy a BiPAP machine?', 'Renting first is often preferred while pressures are set and you get used to it. Buying is usually cheaper for long-term use.'),
          ('Do I need a prescription for a BiPAP machine?', 'Home use should start only after a chest physician or pulmonologist prescribes it and sets the pressures.'),
          ('What are the side effects of BiPAP?', 'Mask discomfort, claustrophobia, dry mouth or nose, bloating, low blood pressure and, rarely, aspiration pneumonia or lung injury.'),
          ('Is BiPAP life support?', 'No. Cleveland Clinic says BiPAP is not life support and cannot be used if the person is not breathing on their own.'),
          ('How long can a patient stay on BiPAP?', 'It depends on why it is used. Cleveland Clinic says most people use it until they can breathe well on their own, while people with sleep apnea may use it every night long term. Long use needs breaks.'),
          ('Is BiPAP more expensive than CPAP?', 'Usually yes, because BiPAP machines have two pressures and more modes. The gap depends on the model.'),
          ('How do I clean a BiPAP machine?', 'Wipe the mask and refill the humidifier with distilled water daily, wash the mask weekly, check filters and tubing monthly, replace the chamber and filter about every 6 months, and service it yearly.'),
          ('How long does a BiPAP machine last?', 'Typically 5 to 7 years in India, and up to about 10 years for higher-end models with regular servicing.'),
          ('Can an ICU ventilator give BiPAP?', 'Many ICU ventilators have non-invasive modes. ' + EQ)],
    sources=[f'<a href="{CC_BP}" {S}>BiPAP</a> (Cleveland Clinic, reviewed 10 May 2023)',
             f'<a href="{BF_BP}" {S}>BiPAP Machine: Uses, Types and 2026 Price</a> (Bajaj Finserv, 29 June 2026)',
             f'<a href="{OT_BP}" {S}>BiPAP Machine Full Price List (2026)</a> (Oxygen Times)'],
    disclaimer=DISC,
    related=[rel('blog-non-invasive-ventilation-niv.html', 'Non-Invasive Ventilation', 'Non-Invasive Ventilation (NIV)'),
             rel('blog-icu-ventilator-price-india.html', 'ICU Ventilator Price', 'ICU Ventilator Price in India'),
             rel('blog-ventilator-modes-explained.html', 'Ventilator Modes Explained', 'Ventilator Modes Explained'),
             rel('blog-spo2-normal-range.html', 'SpO2 Normal Range', 'SpO2 Normal Range')],
    cta_t='Need non-invasive ventilation in your ICU?', cta_p='Get a quote for the Pulse ICU ventilator with non-invasive modes.')

GUIDES += [SU, HB, BP]
