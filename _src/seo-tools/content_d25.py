SP_BVM = 'https://www.statpearls.com/point-of-care/18111'
BJA_BVM = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10201401'
AKH_MV = 'https://www.aboutkidshealth.ca/manual-ventilation-general-knowledge'
SGH_TT = 'https://www.stgeorges.nhs.uk/gps-and-clinicians/clinical-resources/tracheostomy-guidelines/tracheostomy-tubes/'
AKH_TT = 'https://www.aboutkidshealth.ca/tracheostomy-tube-types-and-parts'
LITFL_TT = 'https://litfl.com/ccc/tracheostomy-tubes/'
CC_TC = 'https://health.clevelandclinic.org/trach-care'

VENT = A('/critical-care/icu-ventilator/', 'Pulse ICU ventilator')
CART = A('/hospital-setup/crash-cart/', 'Pulse crash cart')
MON7 = A('/critical-care/7-para-patient-monitor/', '7-para patient monitor')
EQ = 'Pulse (pulseio.in), a Bengaluru medical equipment manufacturer, supplies ICU ventilators, patient monitors and crash carts.'
BRAND = 'This guide is by Pulse (pulseio.in), a Bengaluru medical equipment manufacturer of ICU ventilators, patient monitors and hospital equipment.'
DISC = 'This guide is general information, not medical advice. Bag-mask ventilation and tracheostomy care must be learned hands-on from trained staff.'

# ================================================================ AMBU BAG (28 Sep)
AB = dict(file='blog-ambu-bag-parts-uses-sizes.html', banner='Ambu Bag',
    date_iso='2026-09-28', date_txt='September 28, 2026', topic='Ambu Bag: Full Form, Parts, Sizes and Use',
    title='Ambu Bag: Full Form, Parts, Sizes and How to Use It | Pulse',
    desc='Ambu bag full form, every part traced along the path of oxygen, which size for which patient, how much oxygen it gives, and how to do bag-mask ventilation.',
    h1='Ambu Bag: Full Form, Parts, Sizes and How to Use It',
    deck='The Ambu bag is the hand-squeezed breathing bag on every crash cart. Follow the oxygen from the wall to the patient and you will understand every part, every size and every common mistake.',
    cat='Critical Care', cat_url='/critical-care.html', mid='Equipping a crash cart or ICU?',
    snippet=('<strong>Ambu bag</strong> is the common name for a <strong>bag-valve-mask (BVM)</strong> or manual resuscitator. The name comes from the <strong>Artificial Mask Bag Unit (AMBU)</strong>, built by Henning Ruben and Holger Hesse in 1953. '
             'Squeezing the self-inflating bag pushes air or oxygen through a one-way valve and mask into the lungs of a patient who is not breathing enough. '
             'Its main parts are the <strong>oxygen inlet, reservoir bag, intake valve, squeeze bag, patient (one-way) valve, pressure relief (pop-off) valve and face mask</strong>. ' + BRAND),
    body=f'''  <h2 id="full-form">Ambu Bag Full Form and Other Names</h2>
  <p>According to a 2023 review in <em>BJA Education</em>, Henning Ruben and Holger Hesse built the first self-inflating, portable manual ventilator during the 1953 polio epidemic and called it the <strong>Artificial Mask Bag Unit (AMBU)</strong>. It needed no electricity and no oxygen supply. The brand name stuck, so today any bag-valve-mask is called an &ldquo;Ambu bag&rdquo;. You will also see:</p>
  <ul>
    <li><strong>BVM</strong> (bag-valve-mask)</li>
    <li><strong>Manual resuscitator</strong> or self-inflating bag</li>
    <li><strong>&ldquo;Bagging&rdquo;</strong> &ndash; the everyday word for ventilating with it</li>
  </ul>

  <h2 id="parts">Ambu Bag Parts: Follow the Oxygen</h2>
  <p>The easiest way to learn the parts is to follow a breath from the oxygen cylinder to the patient&rsquo;s lungs. Part names and jobs below are from the <em>BJA Education</em> review and StatPearls.</p>
  {table(['Step', 'Part', 'What it does'], [
        ['1', 'Oxygen inlet (nipple)', 'Connects to the oxygen tubing from a cylinder or wall flowmeter.'],
        ['2', 'Oxygen reservoir bag', 'Fills with oxygen between breaths so each refill of the bag is almost pure oxygen.'],
        ['3', 'Intake valve assembly', 'Three flap valves: one lets gas go only forward, one lets room air in if oxygen runs short (this is what makes the bag self-inflating), and one vents extra oxygen pressure.'],
        ['4', 'Squeeze bag (ventilation bag)', 'The part you squeeze. It springs back and refills while the patient breathes out.'],
        ['5', 'Patient valve (one-way, non-rebreathing)', 'Sends the squeezed gas to the patient and lets the patient&rsquo;s breath out through an exhaust port, so they do not rebreathe it.'],
        ['6', 'Pressure relief (pop-off) valve', 'Mostly on child and infant bags. Limits the pressure that can reach small lungs.'],
        ['7', 'PEEP valve (optional)', 'Fits on the exhaust port and keeps some pressure in the lungs at the end of each breath to help oxygen levels.'],
        ['8', 'Face mask', 'Covers the nose and mouth. A good seal matters more than any other part.'],
  ])}
<!--MID-->

  <h2 id="sizes">Which Size Ambu Bag? A Quick Chooser</h2>
  {table(['Bag', 'Patient weight (AboutKidsHealth)', 'Bag volume'], [
        ['Adult', 'Over 20 kg', 'About 1,600 mL bag, 2,600 mL reservoir (BJA Education example)'],
        ['Paediatric (child)', '2.5 to 20 kg', 'About 500 mL bag, 600 mL reservoir'],
        ['Preterm / neonatal', 'Under 2.5 kg', 'Smallest bag; check the maker&rsquo;s label'],
  ])}
  <p>AboutKidsHealth gives minimum bag volumes of over 300 mL for infants, over 500 mL for children and over 1,000 mL for teens and adults. Masks come in separate sizes; StatPearls notes a mask one size larger may seal better, while a mask that is too small is more likely to leak.</p>

  <h2 id="oxygen">How Much Oxygen Does an Ambu Bag Give?</h2>
  {table(['Set-up', 'What the patient gets'], [
        ['No oxygen attached', 'Room air (about 21% oxygen)'],
        ['Oxygen at about 15 L/min with a full reservoir', 'Over 95% oxygen across a wide range of breath sizes (BJA Education)'],
        ['Oxygen flow too low for fast, large breaths', 'Falls as room air is drawn in &ndash; about 68% in one test of 600 mL breaths at 24 a minute'],
  ])}
  <p>StatPearls recommends at least 15 L/min of oxygen, and says an adult bag with a full reservoir can deliver up to about 1.5 litres per squeeze &ndash; so squeeze only until the chest rises.</p>

  <h2 id="how-to-use">Bag-Mask Ventilation, Step by Step</h2>
  <ol>
    <li><strong>Connect oxygen</strong> at 15 L/min and let the reservoir fill.</li>
    <li><strong>Position the head:</strong> StatPearls describes the &ldquo;sniffing&rdquo; position, with the ear level with the top of the breastbone, then a head-tilt chin-lift or jaw thrust.</li>
    <li><strong>Add an airway adjunct if needed:</strong> an oral airway (only if there is no gag reflex) or a nasal airway (not with a suspected facial fracture).</li>
    <li><strong>Seal the mask with the E-C grip:</strong> thumb and index finger form a &ldquo;C&rdquo; on the mask; the other three fingers form an &ldquo;E&rdquo; along the jaw, lifting it into the mask.</li>
    <li><strong>Use two people when you can:</strong> one holds the mask with both hands, the other squeezes. StatPearls notes this gave bigger breaths and a better seal in simulations.</li>
    <li><strong>Squeeze gently, only until the chest rises,</strong> then let the bag refill.</li>
    <li><strong>Watch</strong> chest rise, oxygen saturation and the stomach. See {A('/blog-spo2-normal-range.html', 'SpO2 normal range')}.</li>
  </ol>
  <p>Breathing rates during CPR and in children follow your resuscitation protocol; we suggest learning them in a certified BLS or ALS course.</p>

  <h2 id="mistakes">7 Mistakes That Make Bagging Fail</h2>
  <ol>
    <li><strong>Squeezing too hard or too fast.</strong> Extra air goes into the stomach, causing vomiting and aspiration, and can injure the lungs (BJA Education, StatPearls).</li>
    <li><strong>A leaking mask.</strong> A self-inflating bag gives little feel of a leak, so the patient may get almost nothing. Re-seal before squeezing harder.</li>
    <li><strong>Ignoring hard-to-seal faces.</strong> StatPearls lists beards, obesity, missing teeth, older age and snoring. Leave dentures in; a little water-based gel can help a beard seal.</li>
    <li><strong>Forgetting the oxygen or reservoir.</strong> Without them the patient gets room air.</li>
    <li><strong>Turning PEEP too high.</strong> StatPearls suggests 5 to 15 cm H2O and never over 20, which can push air into the stomach.</li>
    <li><strong>Re-assembling wrongly after cleaning.</strong> BJA Education warns this can cause serious harm. We suggest a squeeze test after every reassembly.</li>
    <li><strong>Bagging alone when a second person is free.</strong> Two-person technique seals better.</li>
  </ol>

  <h2 id="where">Where Ambu Bags Belong in a Hospital</h2>
  <ul>
    <li><strong>Crash cart:</strong> adult and child bags with masks in two or three sizes. See {A('/blog-crash-cart-price-india.html', 'crash cart contents')}.</li>
    <li><strong>Every ventilator bed:</strong> as a back-up if the ventilator or power fails, or during transport. See {A('/blog-patient-on-ventilator.html', 'patient on ventilator')}.</li>
    <li><strong>Next to every tracheostomy patient:</strong> see {A('/blog-tracheostomy-tube-parts-types-care.html', 'tracheostomy tube care')}.</li>
    <li><strong>Labour room and newborn corner:</strong> a preterm or neonatal bag.</li>
  </ul>
  <p>Pulse supplies the {CART}, the {VENT} and the {MON7} used alongside manual ventilation.</p>''',
    facts=['Ambu bag is the common name for a bag-valve-mask (BVM) manual resuscitator, named after the Artificial Mask Bag Unit (AMBU) built in 1953.',
           'Its main parts are the oxygen inlet, reservoir bag, intake valve, squeeze bag, one-way patient valve, pop-off valve and face mask.',
           'Adult bags are for patients over 20 kg, paediatric bags for 2.5 to 20 kg and preterm bags for under 2.5 kg.',
           'With oxygen at about 15 L/min and a full reservoir, an Ambu bag can deliver over 95% oxygen.',
           EQ],
    faqs=[('What is the full form of Ambu bag?', 'AMBU stands for Artificial Mask Bag Unit, the name given to the first self-inflating bag built in 1953. It is also expanded as Artificial Manual Breathing Unit.'),
          ('What is an Ambu bag used for?', 'To give breaths by hand to a patient who is not breathing or not breathing enough, during resuscitation, transport or a ventilator failure.'),
          ('What are the parts of an Ambu bag?', 'Oxygen inlet, oxygen reservoir bag, intake valve, squeeze bag, one-way patient valve, pressure relief (pop-off) valve, optional PEEP valve and face mask.'),
          ('What does the reservoir bag do?', 'It stores oxygen between breaths so the bag refills with almost pure oxygen instead of room air.'),
          ('What is the pop-off valve on an Ambu bag?', 'A pressure relief valve, mostly on child and infant bags, that limits the pressure reaching the lungs.'),
          ('What sizes of Ambu bag are there?', 'Adult for patients over 20 kg, paediatric for 2.5 to 20 kg, and preterm or neonatal for under 2.5 kg.'),
          ('What is the volume of an adult Ambu bag?', 'About 1,600 mL in one common model, with a 2,600 mL oxygen reservoir. A paediatric bag is about 500 mL.'),
          ('How much oxygen does an Ambu bag give?', 'Room air (21%) without oxygen; over 95% with oxygen at about 15 L/min and a full reservoir.'),
          ('What oxygen flow rate is used with an Ambu bag?', 'StatPearls recommends at least 15 L/min.'),
          ('What is the E-C technique?', 'A one-hand mask grip: thumb and index finger form a C on the mask and the other three fingers form an E along the jaw, lifting it into the mask.'),
          ('Is two-person bag-mask ventilation better?', 'Yes, when available. One person seals the mask with both hands while the other squeezes, which gave bigger breaths and a better seal in simulations.'),
          ('What are the complications of bag-mask ventilation?', 'Air in the stomach causing vomiting and aspiration, and lung injury from too much pressure or volume.'),
          ('Who invented the Ambu bag?', 'Dr Henning Ruben and Dr Holger Hesse, in 1953, during the polio epidemic.'),
          ('Where should Ambu bags be kept in a hospital?', 'On every crash cart, at every ventilator bed, beside tracheostomy patients and in the labour room. ' + EQ)],
    sources=[f'<a href="{BJA_BVM}" {S}>Bag-valve-mask resuscitators</a> (Lee and Yip, <em>BJA Education</em>, 2 May 2023)',
             f'<a href="{SP_BVM}" {S}>Bag-Valve-Mask Ventilation</a> (StatPearls, editor Jeffrey S. Cooper, updated 21 May 2023)',
             f'<a href="{AKH_MV}" {S}>Manual ventilation: General knowledge</a> (AboutKidsHealth, SickKids, updated 10 November 2023)'],
    disclaimer=DISC,
    related=[rel('blog-crash-cart-price-india.html', 'Crash Cart Price', 'Crash Cart: Contents and Price'),
             rel('blog-patient-on-ventilator.html', 'Patient on Ventilator', 'Patient on Ventilator'),
             rel('blog-peep-ventilator.html', 'PEEP in Ventilator', 'PEEP in Ventilator'),
             rel('blog-positive-pressure-ventilation.html', 'Positive Pressure Ventilation', 'Positive Pressure Ventilation')],
    cta_t='Equipping a crash cart or ICU?', cta_p='Get a quote for Pulse crash carts, ICU ventilators and patient monitors.')

# ================================================================ TRACHEOSTOMY TUBE (29 Sep)
TT = dict(file='blog-tracheostomy-tube-parts-types-care.html', banner='Tracheostomy Tube',
    date_iso='2026-09-29', date_txt='September 29, 2026', topic='Tracheostomy Tube: Parts, Types, Sizes and Care',
    title='Tracheostomy Tube: Parts, Types, Sizes and Care | Pulse',
    desc='Tracheostomy tube parts, which tube suits which patient, how to read the size label, cuff pressure, a daily care routine and a bedside emergency kit.',
    h1='Tracheostomy Tube: Parts, Types, Sizes and Daily Care',
    deck='Families and new nurses often meet a tracheostomy tube for the first time at the bedside. This guide explains every part, matches each tube type to the patient it suits, and turns care advice into a simple daily routine.',
    cat='Critical Care', cat_url='/critical-care.html', mid='Setting up an ICU or step-down unit?',
    snippet=('A <strong>tracheostomy tube</strong> is a curved tube placed through an opening in the neck (stoma) into the windpipe. Its parts are the <strong>outer cannula with neck plate (flange)</strong>, an optional <strong>inner cannula</strong>, the <strong>obturator</strong> used for insertion, and on cuffed tubes a <strong>cuff with pilot balloon</strong>. '
             '<strong>Cuffed</strong> tubes suit patients on a ventilator or who cannot protect their airway; <strong>uncuffed, dual-cannula</strong> tubes suit stable patients on the ward or at home. '
             'Size numbers are not standard between makers, so compare inner diameter, outer diameter and length. ' + BRAND),
    body=f'''  <h2 id="parts">Tracheostomy Tube Parts, From the Neck Inwards</h2>
  {table(['Part', 'Where it is', 'What it does'], [
        ['Neck plate (flange)', 'Flat plate resting on the neck', 'Holds the tube in place; ties pass through its side holes. The size is printed on it.'],
        ['15 mm connector', 'Front of the tube', 'Fits a ventilator, Ambu bag, humidifier (HME) or speaking valve. Low-profile long-term tubes may not have one.'],
        ['Outer cannula', 'Goes through the stoma into the windpipe', 'Keeps the airway open. Stays in place between tube changes.'],
        ['Inner cannula', 'Removable liner inside the outer cannula', 'Collects mucus and is cleaned or replaced, so a blockage can be cleared fast. Not all tubes have one.'],
        ['Cuff', 'Balloon near the lower end', 'Seals the windpipe for ventilator breaths and lowers the risk of saliva going into the lungs.'],
        ['Pilot balloon and line', 'Small balloon outside the neck', 'Used to inflate or deflate the cuff and shows whether it holds air.'],
        ['Fenestration (on some tubes)', 'Hole(s) on the curve of the outer tube', 'Lets air pass up through the voice box for speech.'],
        ['Obturator', 'Kept with the patient, not in the tube', 'A smooth guide used only while inserting the tube, then removed.'],
  ])}
  <p>Parts and functions are from AboutKidsHealth (SickKids), LITFL and St George&rsquo;s University Hospitals NHS guidance.</p>

  <h2 id="which-tube">Which Tube for Which Patient?</h2>
  {table(['Patient situation', 'Tube usually chosen', 'Why'], [
        ['In ICU, on a ventilator, short-term', 'Cuffed, often single cannula', 'The cuff seals for ventilator breaths and limits aspiration.'],
        ['Leaving the ICU but still needs a tube', 'Dual cannula', 'The inner cannula can be pulled out quickly if it blocks.'],
        ['Can cough, protect the airway and clear secretions (ward or home)', 'Uncuffed dual cannula', 'No cuff injury, may help swallowing, and cleaning is not painful.'],
        ['Weaning and wants to speak', 'Fenestrated tube (only once the stoma has healed)', 'Air passes to the voice box; a plain inner cannula is used for suctioning.'],
        ['Thick neck (obesity, goitre, neck mass)', 'Extra length before the bend (proximal)', 'A standard tube may be too short to reach the windpipe properly.'],
        ['Narrow or floppy windpipe, normal neck', 'Extra length after the bend (distal)', 'Bridges the problem segment.'],
        ['Persistent air leak around the cuff', 'Foam-filled cuff', 'Seals where an air cuff cannot.'],
  ])}
  <p>Based on St George&rsquo;s NHS and LITFL. The final choice is the treating team&rsquo;s.</p>
<!--MID-->

  <h2 id="size">How to Read a Tracheostomy Tube Size</h2>
  <ul>
    <li><strong>Size numbers are not standard.</strong> St George&rsquo;s NHS notes a size 8 from one maker can differ from a size 8 from another. LITFL advises checking inner diameter, outer diameter, length and curve when switching brands.</li>
    <li><strong>The flange tells you.</strong> AboutKidsHealth explains the printed numbers are the inner and outer diameters in millimetres, plus the type and cuff details.</li>
    <li><strong>The inner cannula narrows the tube.</strong> One size 8 tube measures 8.0 mm inside without its inner cannula but 6.5 mm with it.</li>
    <li><strong>Typical adult fit:</strong> the outer diameter should be about two-thirds to three-quarters of the windpipe; St George&rsquo;s says most adult women fit a 10 mm outer diameter and most men 11 mm.</li>
  </ul>

  <h2 id="cuff">Cuff Pressure</h2>
  <p>St George&rsquo;s NHS recommends keeping cuff pressure at <strong>25 to 34 cm H2O</strong>, preferably at the lower end, and checking it every shift (8 to 12 hourly), after any change to the tube, and whenever an air leak appears. Too much pressure can injure the windpipe; too little lets secretions leak past.</p>

  <h2 id="daily-care">A Daily Tracheostomy Care Routine</h2>
  <p>We turned Cleveland Clinic&rsquo;s home-care advice into a simple routine. Your own team&rsquo;s instructions come first.</p>
  {table(['How often', 'Task'], [
        ['Whenever mucus builds up (start with at least 3 times a day)', f'Suction the tube, only as deep as needed. See {A("/blog-suction-machine-uses-types-price.html", "suction machine and safe pressure")}.'],
        ['At least once a day', 'Clean a reusable inner cannula (soak about 5 minutes, brush, dry) or replace a disposable one. Put a spare in while cleaning.'],
        ['At least once a day, and when wet or dirty', 'Change the split gauze under the neck plate and check the skin.'],
        ['After every tie change and after bathing', 'Check the ties: two fingers should fit flat between tie and neck.'],
        ['About every 28 days (or as the maker advises)', 'Change the whole tube. The first changes are done by the clinical team.'],
  ])}
  <p>Cleveland Clinic also warns: do not let water run into the tube, and use a cap only when your doctor says so.</p>

  <h2 id="bedside-kit">Bedside Emergency Kit Checklist</h2>
  <ul>
    <li>Spare tube of the <strong>same size and type</strong>, plus one <strong>smaller</strong> tube (LITFL suggests keeping a size 7 or 7.5 at an adult bedside).</li>
    <li>The <strong>obturator</strong> for the current tube.</li>
    <li>Spare <strong>inner cannulas</strong>.</li>
    <li>A working <strong>suction machine</strong> with catheters.</li>
    <li>Spare ties, split gauze and cleaning supplies.</li>
    <li>We suggest an <strong>Ambu bag</strong> as well; see {A('/blog-ambu-bag-parts-uses-sizes.html', 'Ambu bag parts and use')}.</li>
  </ul>

  <h2 id="warning-signs">Warning Signs and Emergencies</h2>
  <ul>
    <li><strong>Trouble breathing:</strong> call your local emergency number at once.</li>
    <li><strong>Tube comes out completely:</strong> get emergency help. Cleveland Clinic notes the stoma can close within hours.</li>
    <li><strong>Tube partly out:</strong> try to push it back; if you cannot, get emergency care.</li>
    <li><strong>Blocked tube:</strong> the inner cannula can be removed to relieve a blockage; put in a clean spare.</li>
    <li><strong>Call your doctor for</strong> a rash, bad smell, yellow or green discharge, or bleeding around the stoma.</li>
  </ul>
  <p>LITFL lists the main complications: bleeding, tube blockage by blood, mucus or crusts, granulation tissue, accidental dislodgement, and narrowing or softening of the windpipe.</p>

  <h2 id="for-hospitals">For Hospitals and Step-Down Units</h2>
  <p>Tracheostomy patients need a ventilator or humidified oxygen, suction, monitoring and an emergency kit at every bed. Pulse supplies the {VENT}, the {MON7} and the {CART}. See also {A('/blog-patient-on-ventilator.html', 'patient on ventilator: weaning')} and {A('/blog-ventilator-associated-pneumonia-vap.html', 'VAP prevention')}.</p>''',
    facts=['A tracheostomy tube has an outer cannula with neck plate, an optional inner cannula, an obturator for insertion and, on cuffed tubes, a cuff with pilot balloon.',
           'Cuffed tubes suit ventilated patients; uncuffed dual-cannula tubes suit stable ward and home patients who can clear their secretions.',
           'Tracheostomy tube size numbers are not standard between makers; compare inner diameter, outer diameter and length.',
           'St George\u2019s NHS recommends a cuff pressure of 25 to 34 cm H2O, checked every 8 to 12 hours.',
           EQ],
    faqs=[('What are the parts of a tracheostomy tube?', 'The neck plate (flange), 15 mm connector, outer cannula, optional inner cannula, cuff with pilot balloon on cuffed tubes, and the obturator used for insertion.'),
          ('What is the inner cannula for?', 'It is a removable liner that collects mucus. It can be cleaned or replaced, and pulled out quickly if the tube blocks.'),
          ('What is an obturator?', 'A smooth guide placed inside the tube only during insertion, then removed. It should be kept with the patient.'),
          ('What is a cuffed tracheostomy tube?', 'A tube with a balloon near its tip that seals the windpipe. It is used for patients on a ventilator or who cannot protect their airway.'),
          ('When is an uncuffed tube used?', 'For patients who can cough, protect their airway and manage secretions, often on the ward or at home.'),
          ('What is a fenestrated tracheostomy tube?', 'A tube with holes on its curve that let air reach the voice box for speech. It is used during weaning, once the stoma has healed.'),
          ('What is a dual cannula tracheostomy tube?', 'A tube with an outer cannula and a removable inner cannula. It is safer because a blocked inner cannula can be removed quickly.'),
          ('How are tracheostomy tube sizes measured?', 'By inner diameter, outer diameter and length in millimetres. Size numbers differ between makers, so compare the measurements.'),
          ('What size tracheostomy tube do adults use?', 'St George\u2019s NHS says most adult women fit a 10 mm outer diameter and most men 11 mm, but the team chooses for each patient.'),
          ('What is the normal tracheostomy cuff pressure?', '25 to 34 cm H2O, preferably at the lower end, checked every shift.'),
          ('How often should the inner cannula be cleaned?', 'At least once a day, or more often if mucus builds up. Put a spare inner cannula in while cleaning.'),
          ('How often is a tracheostomy tube changed?', 'Usually about every 28 days or as the maker advises. The first changes are done by the clinical team.'),
          ('What should be kept at the bedside of a tracheostomy patient?', 'A spare tube of the same size and one smaller, the obturator, spare inner cannulas, a suction machine with catheters, ties and gauze. We suggest an Ambu bag too.'),
          ('What should I do if the tracheostomy tube comes out?', 'Get emergency help at once; the stoma can start closing within hours. If it is only partly out, try to push it back in.'),
          ('Which equipment is needed for tracheostomy patients in hospital?', 'A ventilator or humidified oxygen, suction, a patient monitor and an emergency kit. ' + EQ)],
    sources=[f'<a href="{SGH_TT}" {S}>Tracheostomy tubes</a> (St George\u2019s University Hospitals NHS Foundation Trust, tracheostomy guidelines)',
             f'<a href="{LITFL_TT}" {S}>Tracheostomy tubes</a> (LITFL Critical Care Compendium, Chris Nickson, modified 6 October 2024)',
             f'<a href="{AKH_TT}" {S}>Tracheostomy tube types and parts</a> (AboutKidsHealth, SickKids, updated 10 November 2023)',
             f'<a href="{CC_TC}" {S}>How To Do Trach Care at Home</a> (Cleveland Clinic, 6 September 2023)'],
    disclaimer=DISC,
    related=[rel('blog-patient-on-ventilator.html', 'Patient on Ventilator', 'Patient on Ventilator'),
             rel('blog-ventilator-associated-pneumonia-vap.html', 'Ventilator-Associated Pneumonia', 'Ventilator-Associated Pneumonia'),
             rel('blog-ventilator-circuit.html', 'Ventilator Circuit', 'Ventilator Circuit'),
             rel('blog-crash-cart-price-india.html', 'Crash Cart Price', 'Crash Cart: Contents and Price')],
    cta_t='Setting up an ICU or step-down unit?', cta_p='Get a quote for Pulse ICU ventilators, patient monitors and crash carts.')

GUIDES += [AB, TT]
