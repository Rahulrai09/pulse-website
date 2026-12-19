document.addEventListener('DOMContentLoaded', function() {

    const headerHTML = `

    <!-- ANNOUNCEMENT BAR -->

    <style>

      .ann-bar {

        background: var(--ann-bg, #1e2f6b);

        padding: 9px 5%;

        text-align: center;

        overflow: hidden;

      }

      .ann-track {

        display: flex;

        align-items: center;

        justify-content: center;

        gap: 8px;

        flex-wrap: nowrap;

        animation: none !important;

      }



      /* --- Mobile Banner Fixes --- */

      @media (max-width: 767px) {

        .ann-bar {

          padding: 6px 12px !important;

          min-height: auto !important;

          height: auto !important;

        }

        .ann-track {

          flex-wrap: wrap !important;

          justify-content: center !important;

          align-items: center !important;

          text-align: center !important;

          gap: 4px !important;

          animation: none !important;

        }

        .ann-item, .ann-item a {

          white-space: normal !important;

          overflow: visible !important;

          text-overflow: unset !important;

          font-size: 12px !important;

          line-height: 1.4 !important;

          display: inline !important;

        }

      }

      @media (max-width: 400px) {

        .ann-item, .ann-item a {

          font-size: 11px !important;

        }

      }

      .dropdown-more-btn {

        display: inline-block;

        margin-top: 12px;

        padding: 6px 16px;

        border: 1px solid rgba(255,255,255,0.4);

        border-radius: 4px;

        color: #ffffff;

        font-size: 13px;

        text-decoration: none;

        transition: background 0.2s;

      }

      .dropdown-more-btn:hover {

        background: rgba(255,255,255,0.1);

      }

      

      @media (max-width: 768px) {

        .mobile-search-item { display: none !important; }

        .mob-search-btn {

          display: flex;

          align-items: center;

          justify-content: center;

          background: none;

          border: none;

          cursor: pointer;

          padding: 6px;

          color: #fff;

        }

        .mob-search-overlay {

          display: none;

          position: absolute;

          top: 100%; left: 0; right: 0;

          background: #1B2F6E;

          padding: 14px 16px;

          z-index: 9999;

          align-items: center;

          gap: 10px;

        }

        .mob-search-overlay.open { display: flex; }

        .mob-search-overlay input {

          flex: 1;

          padding: 10px 14px;

          border-radius: 6px;

          border: none;

          font-size: 15px;

          outline: none;

        }

        .mob-search-overlay button {

          background: none;

          border: none;

          color: #fff;

          font-size: 22px;

          cursor: pointer;

          padding: 4px 8px;

        }

      }

      @media (min-width: 769px) {

        .mobile-search-item { display: none !important; }

        .mob-search-btn { display: none !important; }

        .mob-search-overlay { display: none !important; }

      }

      .contact-modal-overlay { display:flex; position:fixed; top:0; left:0; width:100%; height:100%; background:rgba(0,0,0,0); z-index:9999; align-items:center; justify-content:center; opacity:0; visibility:hidden; pointer-events:none; transition:opacity 0.5s ease, background 0.5s ease, visibility 0.5s; }
      .contact-modal-overlay.open { background:rgba(0,0,0,0.5); opacity:1; visibility:visible; pointer-events:all; }
      .contact-modal { transform:scale(0.95); opacity:0; transition:transform 0.5s ease, opacity 0.5s ease; }
      .contact-modal-overlay.open .contact-modal { transform:scale(1); opacity:1; }

      .contact-modal-overlay.open { display:flex; }

      .contact-modal { background:#fff; border-radius:12px; padding:40px; width:90%; max-width:480px; position:relative; }

      .contact-modal h2 { font-size:0.85rem; font-weight:400; color:#999; margin-bottom:0; text-align:center; }

      .contact-modal p { color:#666; font-size:0.9rem; margin-bottom:24px; }

      .contact-modal input { width:100%; padding:12px 16px; border:1px solid #ddd; border-radius:8px; margin-bottom:16px; font-size:0.95rem; font-family:'Inter',sans-serif; box-sizing:border-box; }

      .contact-modal input:focus { outline:none; border-color:#1c2b5e; }

      .contact-modal .submit-btn { width:100%; padding:14px; background:#1c2b5e; color:#fff; border:none; border-radius:8px; font-size:1rem; font-weight:600; cursor:pointer; }

      .contact-modal .submit-btn:hover { background:#F07C2A; }

      .contact-modal .whatsapp-btn { display:none; width:100%; padding:14px; background:#25D366; color:#fff; border:none; border-radius:8px; font-size:1rem; font-weight:600; cursor:pointer; margin-top:12px; text-align:center; text-decoration:none; }

      .contact-modal .whatsapp-btn.show { display:block; }

      .contact-modal-close { position:absolute; top:16px; right:20px; font-size:1.4rem; cursor:pointer; color:#999; background:none; border:none; }

      .contact-success { display:none; text-align:center; padding:20px 0; }

      .contact-success.show { display:block; }

      .contact-form-fields.hide { display:none; }

    </style>

    <div class="ann-bar">

      <div class="ann-track">

        <span class="ann-item">

          ET: Pulse raises $4M seed round led by 

          3one4 Capital &nbsp;—&nbsp;

          <a href="/blog-pulse-4million.html"

             style="color:#F59A4C;font-weight:700;

                    text-decoration:none;">

            Read More →

          </a>

        </span>

      </div>

    </div>



    <!-- NAV -->

      <nav id="main-nav" style="position:relative;">

      <a href="/" class="nav-logo">

        <img src="/image/pulse-logo.webp" alt="Pulse" width="300" height="97">

      </a>

      <ul class="nav-links">

        <li><a href="/about.html">About Us</a></li>

        <li><a href="/who-we-serve.html">Who We Serve</a></li>

        <li><a href="/#why-pulse">Why Pulse</a></li>

        <li><a href="/#excellence">How It Works</a></li>

        <li class="nav-item-mega" id="products-mega-li">

          <a href="#" class="mega-trigger" style="display:flex;align-items:center;">Products <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="width:14px;height:14px;margin-left:4px;"><polyline points="6 9 12 15 18 9"/></svg></a>

          <div class="mega-menu" id="products-mega-menu">

            <div class="products-dropdown">

              <!-- COLUMN 1: Categories -->

              <div class="col-categories">

                <p class="col-label">BY CATEGORY</p>

                <div class="category-row active" data-cat="Critical Care" data-href="/critical-care.html">

                  <a href="/critical-care.html" class="category-name">Critical Care</a>

                  <span class="chevron">&#8964;</span>

                </div>

                <div class="category-row" data-cat="Renal Care" data-href="/renal-care.html">

                  <a href="/renal-care.html" class="category-name">Renal Care</a>

                  <span class="chevron">&#8964;</span>

                </div>

                <div class="category-row" data-cat="Cardiac Care" data-href="/cardiac-care.html">

                  <a href="/cardiac-care.html" class="category-name">Cardiac Care</a>

                  <span class="chevron">&#8964;</span>

                </div>

                <div class="category-row" data-cat="Surgical" data-href="/surgical.html">

                  <a href="/surgical.html" class="category-name">Surgical</a>

                  <span class="chevron">&#8964;</span>

                </div>

                <div class="category-row" data-cat="IVD" data-href="/ivd-diagnostics.html">
                  <a href="/ivd-diagnostics.html" class="category-name">IVD</a>
                  <span class="chevron">&#8964;</span>
                </div>

                <div class="category-row" data-cat="Aesthetics" data-href="/aesthetics.html">

                  <a href="/aesthetics.html" class="category-name">Aesthetics</a>

                  <span class="chevron">&#8964;</span>

                </div>

                <div class="category-row" data-cat="Mobility" data-href="https://pulsemotion.in/">

                  <a href="https://pulsemotion.in/" class="category-name">Mobility</a>

                  <span class="chevron">&#8964;</span>

                </div>

                <div class="category-row" data-cat="Hospital Setup" data-href="/hospital-setup.html">

                  <a href="/hospital-setup.html" class="category-name">Hospital Setup</a>

                  <span class="chevron">&#8964;</span>

                </div>

              </div>

              <!-- COLUMN 2: Sub-products flyout -->

              <div class="col-products" id="mega-col-products">

                <p class="col-label" id="mega-col-products-label">CRITICAL CARE</p>

                <a href="/critical-care/icu-ventilator/" class="sub-product-link dropdown-product-link" data-image="/image/pulse-ventilator.opt.webp" data-label="ICU Ventilator">&#8594; ICU Ventilator</a>

                <a href="/critical-care/anesthesia-workstation/" class="sub-product-link dropdown-product-link" data-image="/image/Critical%20care/anesthesia-workstation-transparent.opt.webp" data-label="Anesthesia Workstation">&#8594; Anesthesia Workstation</a>

                <a href="/critical-care/3-channel-ecg-machine/" class="sub-product-link dropdown-product-link" data-image="/image/Critical%20care/ecg-machine-3-channel-transparent.opt.webp" data-label="3-Channel ECG Machine">&#8594; 3-Channel ECG Machine</a>

                <a href="/critical-care/6-channel-ecg-machine/" class="sub-product-link dropdown-product-link" data-image="/image/Critical%20care/6-channel-ecg-machine-transparent.opt.webp" data-label="6-Channel ECG Machine">&#8594; 6-Channel ECG Machine</a>

                <a href="/critical-care/12-channel-ecg-machine/" class="sub-product-link dropdown-product-link" data-image="/image/Critical%20care/12-channel-ecg-machine-transparent.opt.webp" data-label="12-Channel ECG Machine">&#8594; 12-Channel ECG Machine</a>

                <a href="/critical-care/5-para-patient-monitor/" class="sub-product-link dropdown-product-link" data-image="/image/Critical%20care/patient-monitor-transparent.opt.webp" data-label="5-Para Patient Monitor">&#8594; 5-Para Patient Monitor</a>

                <a href="/critical-care/7-para-patient-monitor/" class="sub-product-link dropdown-product-link" data-image="/image/Critical%20care/7-para-patient-monitor-transparent.opt.webp" data-label="7-Para Patient Monitor">&#8594; 7-Para Patient Monitor</a>

                <a href="/critical-care/infusion-pump/" class="sub-product-link dropdown-product-link" data-image="/image/Critical%20care/infusion-pump-transparent.opt.webp" data-label="Infusion Pump">&#8594; Infusion Pump</a>

                <a href="/critical-care/syringe-pump/" class="sub-product-link dropdown-product-link" data-image="/image/Critical%20care/syringe-pump-transparent.opt.webp" data-label="Syringe Pump">&#8594; Syringe Pump</a>

                <a href="/critical-care.html" class="dropdown-more-btn">More &rarr;</a>

              </div>

              <!-- COLUMN 3: Featured product -->

              <div class="col-featured">

                <p class="col-label">MOST FEATURED PRODUCT</p>

                <div class="featured-card">

                  <div class="fc-img"><img src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt="" style="width:100%; height:100%; object-fit:contain;" class="featured-product-img" decoding="async"></div>

                  <h6 class="featured-product-label" style="color: #ffffff;">OT Light — Four Reflector</h6>

                  <a href="/critical-care/icu-ventilator/" class="fc-link">View Product &rarr;</a>

                </div>

              </div>

            </div>

          </div>

        </li>

        <li><a href="/quality.html">Quality</a></li>

        <li class="nav-search-wrapper">

          <button class="nav-search-btn" id="nav-search-btn" aria-label="Search">

            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="width:18px;height:18px;"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>

          </button>

          <div class="nav-search-bar" id="nav-search-bar">

            <input type="text" id="nav-search-input" placeholder="Search products, pages…" autocomplete="off" aria-label="Search site">

            <button class="nav-search-close" id="nav-search-close" aria-label="Close search">&times;</button>

          </div>

        </li>

        <div class="nav-sep"></div>

        <li>

          <a href="#" class="nav-cta" id="nav-contact-btn">Contact Us</a>

          <div class="contact-dropdown" id="nav-contact-dropdown">

            <div class="contact-dropdown-arrow"></div>

            <div class="cd-grid">

              <a href="https://wa.me/919071101108" target="_blank" rel="noopener noreferrer" class="cd-item">

                <div class="cd-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg></div>

                <div class="cd-text">

                  <div class="cd-title">Call Us</div>

                  <div class="cd-sub">+91 90711 01108</div>

                </div>

              </a>

              <a href="https://mail.google.com/mail/?view=cm&to=Info@pulseio.in" target="_blank" rel="noopener noreferrer" class="cd-item">

                <div class="cd-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg></div>

                <div class="cd-text">

                  <div class="cd-title">Email Us</div>

                  <div class="cd-sub">Info@pulseio.in</div>

                </div>

              </a>

              <a href="#" class="cd-item" id="cd-demo-btn">

                <div class="cd-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg></div>

                <div class="cd-text">

                  <div class="cd-title">Request a Demo</div>

                  <div class="cd-sub">Book a free demo</div>

                </div>

              </a>

              <a href="#" class="cd-item" id="cd-quote-btn">

                <div class="cd-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M12 5v4"/><circle cx="12" cy="3" r="2"/><path d="M6 15v-2a6 6 0 0 1 12 0v2"/></svg></div>

                <div class="cd-text">

                  <div class="cd-title">Get a Quote</div>

                  <div class="cd-sub">Get custom pricing</div>

                </div>

              </a>

            </div>

          </div>

        </li>

      </ul>

      <div style="display:flex;align-items:center;gap:4px;margin-left:auto;">

        <!-- Mobile search icon -->

        <button class="mob-search-btn" id="mob-search-btn" aria-label="Search">

          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>

        </button>

        <!-- Hamburger button -->

        <button class="hamburger" id="hamburger-btn" aria-label="Open menu">

          <span></span>

          <span></span>

          <span></span>

        </button>

      </div>



      <!-- Slide-down mobile menu -->

      <div class="mobile-menu" id="mobileMenu">

        <button class="mobile-menu-close" id="mobile-menu-close">&times;</button>

        <a href="/about.html">About Us</a>

        <a href="/who-we-serve.html">Who We Serve</a>

        <a href="/#why-pulse">Why Pulse</a>

        <a href="/#excellence">How It Works</a>

        <div class="mob-nav-item">

          <button class="mob-products-toggle" id="mob-products-toggle" aria-expanded="false">

            Products

            <span class="mob-chevron">&#8964;</span>

          </button>

          <div class="mob-products-submenu" id="mobProductsMenu">

            <a href="/critical-care.html">Critical Care</a>

            <a href="/renal-care.html">Renal Care</a>

            <a href="/cardiac-care.html">Cardiac Care</a>

            <a href="/aesthetics.html">Aesthetics</a>

             <a href="https://pulsemotion.in/">Mobility</a>

            <a href="/surgical.html">Surgical</a>

            <a href="/ivd-diagnostics.html">IVD</a>

            <a href="/hospital-setup.html">Hospital Setup</a>

          </div>

        </div>

        <a href="/quality.html">Quality</a>

        <div style="height: 1px; background: rgba(255,255,255,0.1); margin: 10px 0;"></div>

        <a href="https://wa.me/919071101108" target="_blank" rel="noopener noreferrer">Call Support</a>

        <a href="https://mail.google.com/mail/?view=cm&to=Info@pulseio.in" target="_blank" rel="noopener noreferrer">Email Us</a>

      </div>



      <!-- Mobile search overlay -->

      <div class="mob-search-overlay" id="mob-search-overlay">

        <input type="text" id="mob-search-input" placeholder="Search products, pages…" autocomplete="off">

        <button id="mob-search-close" aria-label="Close">&times;</button>

      </div>

    <div class="contact-modal-overlay" id="contact-modal-overlay">

      <div class="contact-modal">

        <button class="contact-modal-close" id="contact-modal-close">&times;</button>

        <p id="cf-product-name" style="font-size:1.5rem; font-weight:800; color:#F07C2A; margin-bottom:6px; line-height:1.3;"></p>

        <p style="color:#666; font-size:0.88rem; margin-bottom:20px;">Fill the details, our expert will connect with you.</p>

        <div class="contact-form-fields" id="contact-form-fields">

          <input type="text" id="cf-name" placeholder="Your Name *" required />

          <input type="tel" id="cf-contact" placeholder="Contact Number *" required />



          <button class="submit-btn" id="cf-submit">Submit</button>

          <p style="font-size:0.8rem; color:#aaa; text-align:center; margin-top:10px; margin-bottom:0;">Get in Touch with Pulse</p>

        </div>

        <div class="contact-success" id="contact-success">

          <p style="color:#1c2b5e;font-weight:600;font-size:1.1rem;">Thank you! We received your details.</p>

          <p style="color:#666;font-size:0.9rem;">Click below to chat with us on WhatsApp.</p>

          <a class="whatsapp-btn show" id="cf-whatsapp-btn" href="#" target="_blank">&#128172; Chat on WhatsApp</a>

        </div>

      </div>

    </div>

    </nav>

    `;



    const headerContainer = document.getElementById('global-header');

    if (headerContainer) {

        headerContainer.innerHTML = headerHTML;



        // Nav Scroll Effect

        const nav = document.getElementById('main-nav');

        window.addEventListener('scroll', () => {

            if (window.scrollY > 40) {

                nav.classList.add('scrolled');

            } else {

                nav.classList.remove('scrolled');

            }

        });



        // Contact Dropdown Toggle

        const contactBtn = document.getElementById('nav-contact-btn');

        const contactDropdown = document.getElementById('nav-contact-dropdown');

        if (contactBtn && contactDropdown) {

            contactBtn.addEventListener('click', (e) => {

                e.preventDefault();

                e.stopPropagation();

                contactDropdown.classList.toggle('open');

            });

            document.addEventListener('click', () => {

                contactDropdown.classList.remove('open');

            });

            contactDropdown.addEventListener('click', (e) => {

                e.stopPropagation();

            });

        }



        // -- PRODUCTS MEGA MENU: Category hover logic --

        const categoryData = {

          "Critical Care": {

                    "label": "CRITICAL CARE",

                    "products": [

                              {

                                        "name": "ICU Ventilator",

                                        "image": "/image/pulse-ventilator.opt.webp",

                                        "href": "/critical-care/icu-ventilator/"

                              },

                              {

                                        "name": "Anesthesia Workstation",

                                        "image": "/image/Critical%20care/anesthesia-workstation-transparent.opt.webp",

                                        "href": "/critical-care/anesthesia-workstation/"

                              },

                              {

                                        "name": "3-Channel ECG Machine",

                                        "image": "/image/Critical%20care/ecg-machine-3-channel-transparent.opt.webp",

                                        "href": "/critical-care/3-channel-ecg-machine/"

                              },

                              {

                                        "name": "6-Channel ECG Machine",

                                        "image": "/image/Critical%20care/6-channel-ecg-machine-transparent.opt.webp",

                                        "href": "/critical-care/6-channel-ecg-machine/"

                              },

                              {

                                        "name": "12-Channel ECG Machine",

                                        "image": "/image/Critical%20care/12-channel-ecg-machine-transparent.opt.webp",

                                        "href": "/critical-care/12-channel-ecg-machine/"

                              },

                              {

                                        "name": "5-Para Patient Monitor",

                                        "image": "/image/Critical%20care/patient-monitor-transparent.opt.webp",

                                        "href": "/critical-care/5-para-patient-monitor/"

                              },

                              {

                                        "name": "7-Para Patient Monitor",

                                        "image": "/image/Critical%20care/7-para-patient-monitor-transparent.opt.webp",

                                        "href": "/critical-care/7-para-patient-monitor/"

                              },

                              {

                                        "name": "Infusion Pump",

                                        "image": "/image/Critical%20care/infusion-pump-transparent.opt.webp",

                                        "href": "/critical-care/infusion-pump/"

                              },

                              {

                                        "name": "Syringe Pump",

                                        "image": "/image/Critical%20care/syringe-pump-transparent.opt.webp",

                                        "href": "/critical-care/syringe-pump/"

                              }

                    ]

          },

          "Renal Care": {

                    "label": "RENAL CARE",

                    "products": [

                              {

                                        "name": "PDM-6000",

                                        "image": "/image/Renal%20care/pdm-6000-precision-haemodialysis-system-transparent.opt.webp",

                                        "href": "/renal-care/pdm-6000/"

                              },

                              {

                                        "name": "PD-Canova",

                                        "image": "/image/Renal%20care/pd-canova-transparent.opt.webp",

                                        "href": "/renal-care/pd-canova/"

                              },

                              {

                                        "name": "PD-Linepro",

                                        "image": "/image/Renal%20care/pd-linepro-transparent.opt.webp",

                                        "href": "/renal-care/pd-linepro/"

                              },

                              {

                                        "name": "Dialysers",

                                        "image": "/image/Renal%20care/dialysers-transparent.opt.webp",

                                        "href": "/renal-care/dialysers/"

                              },

                              {

                                        "name": "PD-Cath",

                                        "image": "/image/Renal%20care/pd-cath-transparent.opt.webp",

                                        "href": "/renal-care/pd-cath/"

                              },

                              {

                                        "name": "PD-TP",

                                        "image": "/image/Renal%20care/pd-tp-transparent.opt.webp",

                                        "href": "/renal-care/pd-tp/"

                              }

                    ]

          },

          "Cardiac Care": {

                    "label": "CARDIAC CARE",

                    "products": [

                              {

                                        "name": "Optima Inflation Device Kit",

                                        "image": "/image/Cardiac%20care/optima-inflation-device-kit.opt.webp",

                                        "href": "/cardiac-care/optima-inflation-kit/"

                              },

                              {

                                        "name": "Optima Manifolds",

                                        "image": "/image/Cardiac%20care/optima-manifolds.opt.webp",

                                        "href": "/cardiac-care/optima-manifolds/"

                              },

                              {

                                        "name": "AcuSafe Blunt Needle System",

                                        "image": "/image/Cardiac%20care/acusafe-blunt-needle-access-system.opt.webp",

                                        "href": "/cardiac-care/acusafe-blunt-needle/"

                              },

                              {

                                        "name": "Sirova Sirolimus Stent",

                                        "image": "/image/Cardiac%20care/sirova-sirolimus-stent.opt.webp",

                                        "href": "/cardiac-care/sirova-stent/"

                              },

                              {

                                        "name": "Evera Everolimus Stent",

                                        "image": "/image/Cardiac%20care/evera-everolimus-stent.opt.webp",

                                        "href": "/cardiac-care/evera-stent/"

                              },

                              {

                                        "name": "EvroSure Everolimus Stent",

                                        "image": "/image/Cardiac%20care/evrosure-everolimus-stent.opt.webp",

                                        "href": "/cardiac-care/evrosure-stent/"

                              },

                              {

                                        "name": "MedSure Sirolimus Stent",

                                        "image": "/image/Cardiac%20care/medsure-sirolimus-stent.opt.webp",

                                        "href": "/cardiac-care/medsure-stent/"

                              },

                              {

                                        "name": "Resilient Sirolimus Stent",

                                        "image": "/image/Cardiac%20care/resilient-sirolimus-stent.opt.webp",

                                        "href": "/cardiac-care/resilient-stent/"

                              },

                              {

                                        "name": "Mamba Drug-Coated Balloon",

                                        "image": "/image/Cardiac%20care/mamba-drug-coated-balloon.opt.webp",

                                        "href": "/cardiac-care/mamba-drug-coated-balloon/"

                              },

                              {

                                        "name": "Glider PTCA Balloons",

                                        "image": "/image/Cardiac%20care/glider-ptca-balloon.opt.webp",

                                        "href": "/cardiac-care/glider-ptca-balloon/"

                              },

                              {

                                        "name": "Ascribe Cutting Balloon",

                                        "image": "/image/Cardiac%20care/ascribe-cutting-balloon.opt.webp",

                                        "href": "/cardiac-care/ascribe-cutting-balloon/"

                              },

                              {

                                        "name": "GuideX Guidewires",

                                        "image": "/image/Cardiac%20care/guidex-guidewires.opt.webp",

                                        "href": "/cardiac-care/guidex-guidewires/"

                              },

                              {

                                        "name": "AcuSafe Micro-Access Kits",

                                        "image": "/image/Cardiac%20care/acusafe-micro-access-introducer-kits.opt.webp",

                                        "href": "/cardiac-care/acusafe-micro-access/"

                              }

                    ]

          },

          "Surgical": {

                    "label": "SURGICAL",

                    "products": [

                              {

                                        "name": "CircumEase Stapler",

                                        "image": "/image/Surgical/circumease-1.opt.webp",

                                        "href": "/surgical-care/circumease-stapler/"

                              }

                    ]

                  },

                  "IVD": {
          label: "IVD",
          products: [
            { name: "Pulse ZT Smart SAA Biochemistry Analyzer", image: "/image/IVD/zt-smart-saa-biochemistry.opt.webp", href: "/ivd-diagnostics/zt-smart-saa-biochemistry/" },
            { name: "Pulse ZT370 3-Part-Diff Hematology Analyzer", image: "/image/IVD/zt370-hematology-analyzer.opt.webp", href: "/ivd-diagnostics/zt370-hematology-analyzer/" },
            { name: "Pulse ZT360 Auto Hematology Analyzer", image: "/image/IVD/zt360-hematology-analyzer.opt.webp", href: "/ivd-diagnostics/zt360-hematology-analyzer/" }
          ]
        },
                "IVD": {
          label: "IVD",
          products: [
            { name: "Pulse ZT Smart SAA Biochemistry Analyzer", image: "/image/IVD/zt-smart-saa-biochemistry.opt.webp", href: "/ivd-diagnostics/zt-smart-saa-biochemistry/" },
            { name: "Pulse ZT370 3-Part-Diff Hematology Analyzer", image: "/image/IVD/zt370-hematology-analyzer.opt.webp", href: "/ivd-diagnostics/zt370-hematology-analyzer/" },
            { name: "Pulse ZT360 Auto Hematology Analyzer", image: "/image/IVD/zt360-hematology-analyzer.opt.webp", href: "/ivd-diagnostics/zt360-hematology-analyzer/" }
          ]
        },
        "Aesthetics": {

                    "label": "AESTHETICS",

                    "products": [

                              {

                                        "name": "Wavelength Pro X",

                                        "image": "/image/Aesthetics%20images/wavelength-pro-x-transparent.opt.webp",

                                        "href": "/aesthetics/wavelength-pro-x/"

                              },

                              {

                                        "name": "Pi-Code",

                                        "image": "/image/Aesthetics%20images/pi-code-transparent.opt.webp",

                                        "href": "/aesthetics/pi-code/"

                              },

                              {

                                        "name": "Code Factor",

                                        "image": "/image/Aesthetics%20images/code-factor-transparent.opt.webp",

                                        "href": "/aesthetics/code-factor/"

                              },

                              {

                                        "name": "Nodd",

                                        "image": "/image/Aesthetics%20images/nodd-transparent.opt.webp",

                                        "href": "/aesthetics/nodd/"

                              },

                              {

                                        "name": "HYDRAFRAC",

                                        "image": "/image/Aesthetics%20images/hydrafrac-transparent.opt.webp",

                                        "href": "/aesthetics/hydrafrac/"

                              },

                              {

                                        "name": "Cool Shape",

                                        "image": "/image/Aesthetics%20images/cool-shape-transparent.opt.webp",

                                        "href": "/aesthetics/cool-shape/"

                              },

                              {

                                        "name": "Em Code",

                                        "image": "/image/Aesthetics%20images/em-code-transparent.opt.webp",

                                        "href": "/aesthetics/em-code/"

                              },

                              {

                                        "name": "Bbl Super IPL+DPL",

                                        "image": "/image/Aesthetics%20images/bbl-super-ipl-dpl-transparent.opt.webp",

                                        "href": "/aesthetics/bbl-super-ipl-dpl/"

                              },

                              {

                                        "name": "Visage",

                                        "image": "/image/Aesthetics%20images/visage-transparent.opt.webp",

                                        "href": "/aesthetics/visage/"

                              },

                              {

                                        "name": "Excimer",

                                        "image": "/image/Aesthetics%20images/excimer-transparent.opt.webp",

                                        "href": "/aesthetics/excimer/"

                              },

                              {

                                        "name": "Em-Ma",

                                        "image": "/image/Aesthetics%20images/em-ma-transparent.opt.webp",

                                        "href": "/aesthetics/em-ma/"

                              },

                              {

                                        "name": "Skin Analyzer",

                                        "image": "/image/Aesthetics%20images/skin-analyzer-transparent.opt.webp",

                                        "href": "/aesthetics/skin-analyzer/"

                              }

                    ]

          },

          "Mobility": {

                    "label": "MOBILITY",

                    "products": [

                              {

                                        "name": "Pulse HeavyDuty Electric Wheelchair",

                                        "image": "/image/Rehabiliation/motion-pro-1-01.opt.webp",

                                        "href": "https://pulsemotion.in/products/pulse-heavyduty-electric-wheelchair"

                              },

                              {

                                        "name": "Pulse SlimFold Electric Wheelchair",

                                        "image": "/image/Rehabiliation/xtrion-01.opt.webp",

                                        "href": "https://pulsemotion.in/products/pulse-slimfold-electric-wheelchair"

                              },

                              {

                                        "name": "Pulse ComfortRide Electric Wheelchair",

                                        "image": "/image/Rehabiliation/innovax-01.opt.webp",

                                        "href": "https://pulsemotion.in/products/pulse-comfortride-electric-wheelchair"

                              },

                              {

                                        "name": "Pulse Premium Comfort Electric Wheelchair",

                                        "image": "/image/Rehabiliation/aerodrive-1-01.opt.webp",

                                        "href": "https://pulsemotion.in/products/pulse-premium-comfort-electric-wheelchair"

                              },

                              {

                                        "name": "Pulse UltraLight Electric Wheelchair",

                                        "image": "/image/Rehabiliation/joylite-1-01.opt.webp",

                                        "href": "https://pulsemotion.in/products/pulse-ultralight-electric-wheelchair"

                              },

                              {

                                        "name": "Pulse MiniLite Electric Wheelchair",

                                        "image": "/image/Rehabiliation/joylite-2-01.opt.webp",

                                        "href": "https://pulsemotion.in/products/pulse-minilite-electric-wheelchair"

                              },

                              {

                                        "name": "Pulse SmartFold Electric Wheelchair",

                                        "image": "/image/Rehabiliation/smartride-2-01.opt.webp",

                                        "href": "https://pulsemotion.in/products/pulse-smartfold-electric-wheelchair"

                              }

                    ]

          },

          "Hospital Setup": {

                    "label": "HOSPITAL SETUP",

                    "products": [

                              {

                                        "name": "ICU Bed — Five Functional Electric",

                                        "image": "/image/Hospital Furniture/icu-bed-5-function-electric-premium.opt.webp",

                                        "href": "/hospital-setup/icu-bed-5func-electric-deluxe/"

                              },

                              {

                                        "name": "Modular Operation Theatre",

                                        "image": "/image/Hospital Furniture/modular-ot-theatre.opt.webp",

                                        "href": "/hospital-setup/modular-ot/"

                              },

                              {

                                        "name": "OT Light — Four Reflector",

                                        "image": "/image/Hospital Furniture/ot-light-four-reflector.webp",

                                        "href": "/hospital-setup/ot-light-four-reflector/"

                              },

                              {

                                        "name": "OT Light — Premium Globus Dome",

                                        "image": "/image/Hospital Furniture/ot-light-premium-globus-dome.opt.webp",

                                        "href": "/hospital-setup/ot-light-globus-dome/"

                              },

                              {

                                        "name": "OT Examination Light",

                                        "image": "/image/Hospital Furniture/ot-examination-light.opt.webp",

                                        "href": "/hospital-setup/ot-examination-light/"

                              },

                              {

                                        "name": "Medical Gas Pipeline System",

                                        "image": "/image/Hospital Furniture/chatgpt-image-may-28-2026-04-10-39-pm.opt.webp",

                                        "href": "/hospital-setup/medical-gas-pipeline/"

                              }

                    ]

          }

};

        // Expose the real mega-menu product data (name, image, link per category)
        // so other components (e.g. the homepage chatbot) can reuse it for
        // product suggestions without duplicating this list.
        window.PULSE_CATEGORY_PRODUCTS = categoryData;



        const colProductsEl = document.getElementById('mega-col-products');

        const colProductsLabelEl = document.getElementById('mega-col-products-label');

        const categoryRows = document.querySelectorAll('.category-row');

        const megaLi = document.getElementById('products-mega-li');



        function setActiveCategory(catName) {

            const data = categoryData[catName];

            if (!data || !colProductsEl || !colProductsLabelEl) return;

            

            let catHref = '#';

            categoryRows.forEach(row => {

                row.classList.toggle('active', row.dataset.cat === catName);

                if (row.dataset.cat === catName) catHref = row.dataset.href;

            });

            

            colProductsLabelEl.textContent = data.label;

            colProductsEl.querySelectorAll('.sub-product-link, .dropdown-more-btn').forEach(l => l.remove());

            data.products.forEach(p => {

                const a = document.createElement('a');

                a.href = p.href;

                a.className = 'sub-product-link dropdown-product-link';

                

                a.dataset.image = p.image || ('image/Portfolio/' + catName.toLowerCase().replace(/ & /g, '-').replace(/ /g, '-') + '.jpg');

                a.dataset.label = p.name;

                a.textContent = '\u2192 ' + p.name;

                

                a.addEventListener('mouseenter', function () {

                    const img   = document.querySelector('.featured-product-img');

                    const label = document.querySelector('.featured-product-label');

                    const link  = document.querySelector('.fc-link');

                    if (img   && this.dataset.image) img.src         = this.dataset.image;
            if (img && this.dataset.label) img.alt = this.dataset.label;

                    if (label && this.dataset.label) label.textContent = this.dataset.label;

                    if (link) link.href = p.href;

                });

                

                colProductsEl.appendChild(a);

            });

            

            const moreBtn = document.createElement('a');

            moreBtn.href = catHref;

            moreBtn.className = 'dropdown-more-btn';

            moreBtn.innerHTML = 'More &rarr;';

            colProductsEl.appendChild(moreBtn);

            colProductsEl.style.animation = 'none';

            colProductsEl.offsetHeight;

            colProductsEl.style.animation = '';

        }



        if (categoryRows.length && colProductsEl) {

            categoryRows.forEach(row => {

                row.addEventListener('mouseenter', () => {

                    setActiveCategory(row.dataset.cat);

                    const firstLink = colProductsEl.querySelector('.sub-product-link');

                    if (firstLink) {

                        const img = document.querySelector('.featured-product-img');

                        const label = document.querySelector('.featured-product-label');

                        const link = document.querySelector('.fc-link');

                        if (img) { delete img.dataset.pending; img.src = firstLink.dataset.image; }
                        if (img) img.alt = firstLink.dataset.label;

                        if (label) label.textContent = firstLink.dataset.label;

                        if (link) link.href = firstLink.getAttribute('href');

                    }

                });

            });

            

            // Initialize default state to Critical Care on page load

            setActiveCategory('Critical Care');

            const firstLink = colProductsEl.querySelector('.sub-product-link');

            if (firstLink) {

                const img = document.querySelector('.featured-product-img');

                const label = document.querySelector('.featured-product-label');

                const link = document.querySelector('.fc-link');

                if (img) { var megaLiEl = document.getElementById('products-mega-li'); var loadFeatured = function () { if (img.dataset.pending) { img.src = img.dataset.pending; delete img.dataset.pending; } }; img.dataset.pending = firstLink.dataset.image; if (megaLiEl) { ['mouseenter','focusin','click','touchstart'].forEach(function (ev) { megaLiEl.addEventListener(ev, loadFeatured, { once: true, passive: true }); }); } else { loadFeatured(); } } // load featured image only when Products menu first opens
                        if (img) img.alt = firstLink.dataset.label;

                if (label) label.textContent = firstLink.dataset.label;

                if (link) link.href = firstLink.getAttribute('href');

            }

        }



        // Delayed hover dropdown toggle logic for Products Mega Menu

        const megaTrigger = megaLi ? megaLi.querySelector('.mega-trigger') : null;

        const megaMenu = document.getElementById('products-mega-menu');

        let hideTimer;



        const showDropdown = () => {

            clearTimeout(hideTimer);

            if (megaLi) megaLi.classList.add('open');

        };



        const hideDropdown = () => {

            if (megaLi) {

                megaLi.classList.remove('open');

                setActiveCategory('Critical Care'); // Reset active category when menu closes

            }

        };



        if (megaTrigger && megaMenu) {

            megaTrigger.addEventListener('mouseenter', showDropdown);

            megaTrigger.addEventListener('mouseleave', () => {

                hideTimer = setTimeout(hideDropdown, 150);

            });

            megaMenu.addEventListener('mouseenter', showDropdown);

            megaMenu.addEventListener('mouseleave', () => {

                hideTimer = setTimeout(hideDropdown, 150);

            });

        }



        // Modal triggers in dropdown

        const demoBtn = document.getElementById('cd-demo-btn');

        const quoteBtn = document.getElementById('cd-quote-btn');



        if (demoBtn) {

            demoBtn.addEventListener('click', (e) => {

                e.preventDefault();

                contactDropdown.classList.remove('open');

                const demoModal = document.getElementById('demo-modal-overlay');

                if (demoModal) demoModal.classList.add('open');

            });

        }

        if (quoteBtn) {

            quoteBtn.addEventListener('click', (e) => {

                e.preventDefault();

                contactDropdown.classList.remove('open');

                const quoteModal = document.getElementById('quote-modal-overlay');

                if (quoteModal) quoteModal.classList.add('open');

            });

        }



        // Mobile Menu

        const hamburger = document.getElementById('hamburger-btn');

        const mobileMenu = document.getElementById('mobileMenu');

        const mobileClose = document.getElementById('mobile-menu-close');



        // Unified Search Logic

var searchMap = [

  // ── PRODUCT-LEVEL SEARCH ENTRIES ────────────────

  // CRITICAL CARE PRODUCTS

  { keywords: ['ventilator','ventilation','sh320','icu ventilator','sh-320','breathing machine','turbine ventilator','pulse ventilator'], url: '/critical-care/icu-ventilator/' },

  { keywords: ['anesthesia workstation','anaesthesia workstation','anesthesia machine','anaesthesia machine','a-station'], url: '/critical-care/anesthesia-workstation/' },

  { keywords: ['zec3','ecg 3 channel','3 channel ecg','ecg machine 3','vital zec3'], url: '/critical-care/3-channel-ecg-machine/' },

  { keywords: ['zec6','ecg 6 channel','6 channel ecg','ecg machine 6','vital zec6'], url: '/critical-care/6-channel-ecg-machine/' },

  { keywords: ['zec12','ecg 12 channel','12 channel ecg','12 lead ecg','ecg machine 12','vital zec12'], url: '/critical-care/12-channel-ecg-machine/' },

  { keywords: ['zpm5','patient monitor 5','5 para monitor','5 parameter monitor','vital zpm5'], url: '/critical-care/5-para-patient-monitor/' },

  { keywords: ['zpm7','patient monitor 7','7 para monitor','7 parameter monitor','vital zpm7'], url: '/critical-care/7-para-patient-monitor/' },

  { keywords: ['zip1','infusion pump','iv pump','volumetric pump','vital zip1'], url: '/critical-care/infusion-pump/' },

  { keywords: ['zsp1','syringe pump','vital zsp1'], url: '/critical-care/syringe-pump/' },



  // RENAL CARE PRODUCTS

  { keywords: ['dialyser','dialysers','high efficiency dialyser','toxin removal'], url: '/renal-care/dialysers/' },

  { keywords: ['canova','av fistula needle','fistula needle','pd canova'], url: '/renal-care/pd-canova/' },

  { keywords: ['pd cath','haemodialysis catheter','pd-cath','dialysis catheter'], url: '/renal-care/pd-cath/' },

  { keywords: ['linepro','pd linepro','blood tubing set','blood circuit'], url: '/renal-care/pd-linepro/' },

  { keywords: ['pd tp','transducer protector','tp transducer','pd-tp'], url: '/renal-care/pd-tp/' },

  { keywords: ['pdm 6000','pdm-6000','haemodialysis system','dialysis machine','precision haemodialysis'], url: '/renal-care/pdm-6000/' },



  // CARDIAC CARE PRODUCTS

  { keywords: ['sirova','sirolimus stent','sirolimus eluting stent'], url: '/cardiac-care/sirova-stent/' },

  { keywords: ['evera','everolimus stent','everolimus eluting stent'], url: '/cardiac-care/evera-stent/' },

  { keywords: ['evrosure','evro sure','cobalt chromium everolimus stent'], url: '/cardiac-care/evrosure-stent/' },

  { keywords: ['medsure','med sure','side branch stent','bifurcation stent'], url: '/cardiac-care/medsure-stent/' },
  { keywords: ['resilient','resilient stent','rx resilient','sirolimus cobalt chromium stent'], url: '/cardiac-care/resilient-stent/' },

  { keywords: ['mamba','drug coated balloon','drug-coated balloon','dcb','sirolimus balloon','sirolimus coated balloon'], url: '/cardiac-care/mamba-drug-coated-balloon/' },

  { keywords: ['glider','sc balloon','nc balloon','cto balloon','non compliant balloon','semi compliant balloon','ptca balloon','angioplasty balloon','balloon catheter'], url: '/cardiac-care/glider-ptca-balloon/' },
  { keywords: ['ascribe','cutting balloon','coronary cutting balloon','scoring balloon','atherotome','calcified lesion balloon','fibrotic lesion'], url: '/cardiac-care/ascribe-cutting-balloon/' },

  { keywords: ['guidex','guidex guidewire','coronary guidewire'], url: '/cardiac-care/guidex-guidewires/' },

  { keywords: ['optima inflation','inflation kit','inflation device kit','optima inflation kit'], url: '/cardiac-care/optima-inflation-kit/' },

  { keywords: ['optima manifold','cardiac manifold','optima manifolds'], url: '/cardiac-care/optima-manifolds/' },

  { keywords: ['acusafe blunt needle','blunt needle access','cardiac blunt needle'], url: '/cardiac-care/acusafe-blunt-needle/' },

  { keywords: ['micro access introducer','acusafe micro access','micro access kit'], url: '/cardiac-care/acusafe-micro-access/' },

  { keywords: ['introducer kits venous','venous access kit','acusafe introducer'], url: '/cardiac-care/acusafe-introducer-kits/' },



  { keywords: ['optima pressure monitoring','pressure monitoring lines'], url: '/cardiac-care.html' },



  { keywords: ['high pressure injection','1200psi','injection lines'], url: '/cardiac-care.html' },




  // AESTHETICS PRODUCTS

  { keywords: ['bbl','super ipl','dpl','ipl dpl','bbl super'], url: '/aesthetics/bbl-super-ipl-dpl/' },

  { keywords: ['code factor','codefactor'], url: '/aesthetics/code-factor/' },

  { keywords: ['cool shape','coolshape','cryolipolysis machine'], url: '/aesthetics/cool-shape/' },

  { keywords: ['em code','emcode'], url: '/aesthetics/em-code/' },

  { keywords: ['em ma','emma'], url: '/aesthetics/em-ma/' },

  { keywords: ['excimer','excimer laser'], url: '/aesthetics/excimer/' },

  { keywords: ['hydrafrac','hydra frac'], url: '/aesthetics/hydrafrac/' },

  { keywords: ['laser machine range','aesthetics laser'], url: '/aesthetics.html' },

  { keywords: ['nodd'], url: '/aesthetics/nodd/' },

  { keywords: ['pi code','picode'], url: '/aesthetics/pi-code/' },

  { keywords: ['skin analyzer','skin analyser'], url: '/aesthetics/skin-analyzer/' },

  { keywords: ['visage'], url: '/aesthetics/visage/' },

  { keywords: ['wavelength pro','wavelength pro x'], url: '/aesthetics/wavelength-pro-x/' },






  // REHABILITATION PRODUCTS

  { keywords: ['aerodrive wheelchair','aerodrive 6019','aerodrive'], url: 'https://pulsemotion.in/products/pulse-premium-comfort-electric-wheelchair' },

  { keywords: ['autofold smartride','smartride wheelchair','autofold'], url: 'https://pulsemotion.in/products/pulse-smartfold-electric-wheelchair' },

  { keywords: ['innovax','innovax wheelchair'], url: 'https://pulsemotion.in/products/pulse-comfortride-electric-wheelchair' },

  { keywords: ['joylite wheelchair','joylite 9005','joylite'], url: 'https://pulsemotion.in/products/pulse-ultralight-electric-wheelchair' },

  { keywords: ['motion pro wheelchair','motionpro','motion pro 6001'], url: 'https://pulsemotion.in/products/pulse-heavyduty-electric-wheelchair' },

  { keywords: ['xtrion wheelchair','xtrion 6013'], url: 'https://pulsemotion.in/products/pulse-slimfold-electric-wheelchair' },




  { keywords: ['rollator walker','rollator','pulse rollator'], url: 'https://pulsemotion.in/' },



  { keywords: ['folding wheelchair with cushion'], url: 'https://pulsemotion.in/' },



  // HOSPITAL SETUP PRODUCTS

  { keywords: ['icu bed 3 function','3 function electric bed','3 func icu bed'], url: '/hospital-setup/icu-bed-3func-electric/' },

  { keywords: ['icu bed 5 function deluxe','5 func deluxe icu bed'], url: '/hospital-setup/icu-bed-5func-electric-deluxe/' },

  { keywords: ['icu bed 5 function premium','5 func premium icu bed'], url: '/hospital-setup/icu-bed-5func-electric-premium/' },

  { keywords: ['manual icu bed','5 func manual deluxe','manual icu'], url: '/hospital-setup/icu-bed-5func-manual-deluxe/' },

  { keywords: ['fowler bed electric','electric fowler bed'], url: '/hospital-setup/fowler-bed-electric/' },

  { keywords: ['semi fowler electric','semi fowler bed'], url: '/hospital-setup/semi-fowler-electric/' },








  { keywords: ['delivery table hydraulic','hydraulic delivery table'], url: '/hospital-setup/delivery-table-hydraulic/' },

  { keywords: ['delivery table electric','electric delivery table'], url: '/hospital-setup/delivery-table-electric-manual/' },

  { keywords: ['stretcher trolley','hospital stretcher'], url: '/hospital-setup/stretcher-trolley-ms-ss/' },

  { keywords: ['autoclave','sterilizer','hospital autoclave'], url: '/hospital-setup/autoclaves-sterilizers/' },

  { keywords: ['modular ot','modular operation theatre'], url: '/hospital-setup/modular-ot/' },

  { keywords: ['ot light premium camera','camera ot light'], url: '/hospital-setup/ot-light-premium-camera/' },

  { keywords: ['four reflector ot light','4 reflector ot light'], url: '/hospital-setup/ot-light-four-reflector/' },

  { keywords: ['globus dome ot light','globus dome'], url: '/hospital-setup/ot-light-globus-dome/' },




  { keywords: ['examination light','ot examination light'], url: '/hospital-setup/ot-examination-light/' },

  { keywords: ['c-arm ot table','c arm table','carm ot table'], url: '/hospital-setup/ot-table-carm-hydraulic/' },

  { keywords: ['electric ot table','electric manual ot table'], url: '/hospital-setup/ot-table-electric-manual-deluxe/' },

  { keywords: ['hydraulic ot table','general hydraulic ot table'], url: '/hospital-setup/ot-table-general-hydraulic/' },

  { keywords: ['crash cart','ss crash cart'], url: '/hospital-setup/crash-cart/' },

  { keywords: ['emergency trolley','hydraulic emergency trolley'], url: '/hospital-setup/emergency-trolley-hydraulic/' },

  { keywords: ['rapid neo ert','ert trolley','emergency response trolley'], url: '/hospital-setup.html' },

  { keywords: ['emergency cart'], url: '/hospital-setup.html' },

  { keywords: ['baby warmer','infant warmer'], url: '/hospital-setup/baby-warmer/' },

  { keywords: ['medical gas pipeline','gas pipeline'], url: '/hospital-setup/medical-gas-pipeline/' },

  { keywords: ['ss instrument trolley','instrument trolleys'], url: '/hospital-setup/ss-instrument-trolleys/' },




  { keywords: ['medicine cart'], url: '/hospital-setup.html' },

  { keywords: ['hospital wheelchair'], url: '/hospital-setup/wheelchair/' },

  { keywords: ['circumease','circumcision kit','disposable circumcision','circumcision'], url: '/surgical-care/circumease-stapler/' },

  { keywords: ['blood donation chair'], url: '/hospital-setup.html' },













  { keywords: ['stretcher on trolley'], url: '/hospital-setup.html' },



  // ── CRITICAL CARE ──────────────────────────────

  { keywords: [

      'critical care','critical','icu','intensive care',

      'ventilator','icu ventilator','sh320','breathing machine',

        'turbine ventilator','transport ventilator','neonatal ventilator',

      'patient monitor','monitor','vital signs','spo2','ecg',

        'nibp','etco2','ibp','temp','multiparameter',

      'infusion pump','iv pump','drip pump','volumetric pump',

        'flowsync',

      'syringe pump','syringe',

      'anaesthesia','anesthesia','anaesthesia machine',

        'anaesthesia workstation','a-station',

      'ecg machine','ecg monitor','cardioview','12 lead ecg'

    ],

    url: '/critical-care.html'

  },



  // ── RENAL CARE ─────────────────────────────────

  { keywords: [

      'renal','renal care','kidney','nephrology',

      'dialysis','haemodialysis','hemodialysis','dialyser',

      'crrt','continuous renal replacement',

      'fistula','av fistula','fistula needle',

      'dialysis machine','pdm','pdm-6000',

      'blood circuit','tubing set','dialysis tubing',

      'catheter','haemodialysis catheter','pd-cath',

      'transducer','pd-tp','accessory','dialysis accessory',

      'concentrate','bicarbonate','acid concentrate',

      'blood tubing','linepro','pd linepro','canova',

      'transducer protector','tp transducer','pd tp'

    ],

    url: '/renal-care.html'

  },



  // ── CARDIAC CARE ───────────────────────────────

  { keywords: [

      'cardiac','cardiac care','heart','cardiology',

      'stent','drug eluting stent','des','coronary stent',

      'guidewire','coronary guidewire',

      'introducer','sheath','introducer sheath',

      'manifold','cardiac manifold',

      'syringe','cardiac syringe','introducer syringe',

      'cath lab','catheterization',

      'inflation kit','inflation device',

      'radial compression','compression band','blunt needle',

      'introducer kit','venous access','high pressure line',

      'injection line'

    ],

    url: '/cardiac-care.html'

  },



  // ── AESTHETICS ─────────────────────────────────

  { keywords: [

      'aesthetics','aesthetic','aesthetics device',

      'skin','skin care','skin treatment',

      'laser','laser therapy','diode laser',

      'hifu','ultrasound body','body contouring',

      'rf','radiofrequency','rf skin tightening',

      'cryolipolysis','fat freeze','coolsculpting',

      'ipl','intense pulsed light','photorejuvenation',

      'dermapen','microneedling','skin needling',

      'beauty','slimming','wellness','anti-aging',

      'non surgical','non-invasive','body shaping',

      'hair restoration','hair transplant','prp','cool shape',

      'em code','em ma','pi code','visage','nodd',

      'wavelength','excimer','hydrafrac','bbl','code factor',

      'skin analyzer'

    ],

    url: '/aesthetics.html'

  },



  // ── REHABILITATION ────────────────────────────

  { keywords: [

      'rehab','rehabilitation','rehab device',

      'therapy','physiotherapy','physio',

      'mobility','mobility aid','walking aid',

      'muscle recovery','muscle stimulation','ems',

      'tens','nerve stimulation','pain relief',

      'cpmp','compression','lymphedema',

      'tilt table','standing frame','gait trainer',

      'ortho','orthopedic','joint recovery',

      'occupational therapy','stroke recovery',

      'disability','functional restoration',

      'wheelchair','power wheelchair','manual wheelchair',

      'rollator','walker','zimmer frame','cpm','cpm machine',

      'knee cpm','kneeflex','cervical traction','traction unit',

      'traction','softlaser','combistim','tens machine',

      'tens unit','electrical stimulation','ultrasound therapy',

      'us therapy'

    ],

    url: 'https://pulsemotion.in/'

  },



  // ── HOSPITAL SETUP ─────────────────────────────

  { keywords: [

      'hospital setup','hospital','setup','ot setup',

      'operation theatre','operation theater','ot','ot table',

      'laparoscopy','laparoscopic','endoscopy','surgical camera',

      'medical laser','surgical laser','co2 laser',

      'er','emergency room','er setup','emergency setup',

      'ot light','surgical light','examination light',

      'suction machine','electrosurgical','esu',

      'hospital equipment','icu setup','ward setup',

      'hospital bed','icu bed','fowler bed','semi fowler',

      'ldrp bed','pediatric bed','electric bed','manual bed',

      'delivery table','labour bed','stretcher','stretcher trolley',

      'autoclave','sterilizer','modular ot','crash cart',

      'emergency trolley','medicine trolley','instrument trolley',

      'saline stand','stool','round stool','locker','filing cabinet',

      'overbed table','baby warmer','infant warmer','medical gas',

      'gas pipeline','trolley','medicine cart','emergency cart'

    ],

    url: '/hospital-setup.html'

  },



  // ── ABOUT ──────────────────────────────────────

  { keywords: [

      'about','about us','about pulse','company',

      'who we are','our story','team','founders',

      'vision','mission','history','management'

    ],

    url: '/about.html'

  },



  // ── QUALITY & COMPLIANCE ───────────────────────

  { keywords: [

      'quality','compliance','quality compliance',

      'iso','iso 13485','ce','ce mark','ce marking',

      'fda','fda 510k','cdsco','bis','mdr 2017',

      'md13','certification','certified',

      'regulatory','standards','testing'

    ],

    url: '/quality.html'

  },



  // ── SERVICE SUPPORT ────────────────────────────

  { keywords: [

      'service','service support','support',

      'amc','annual maintenance','cmc',

      'maintenance','repair','spare parts',

      'installation','commissioning','on-site service',

      'remote support','service engineer',

      'training','healthcare training','after sales'

    ],

    url: '/service-support.html'

  },



  // ── CONTACT / DEMO / QUOTE ─────────────────────

  { keywords: [

      'contact','contact us','reach us','reach out',

      'demo','request demo','book demo',

      'quote','get quote','pricing','price',

      'call','call back','phone','whatsapp',

      'email','enquiry','inquiry','sales'

    ],

    url: '/#contact'

  },



  // ── WHY PULSE ──────────────────────────────────

  { keywords: [

      'why pulse','why choose','benefits','advantage',

      'features','value','cost','affordable',

      'made in india','homegrown','domestic'

    ],

    url: '/#why-pulse'

  },



  // ── HOW IT WORKS ───────────────────────────────

  { keywords: [

      'how it works','process','how pulse works',

      'engineering','manufacture','delivery','lifecycle',

      'r&d','research','development','stage'

    ],

    url: '/#excellence'

  },

  // ── ARTICLES & INSIGHTS ────────────────────────

  { keywords: [

      'article','articles','insights','blog','news',

      'press','media','publication','read more',

      'latest news','updates','announcement'

    ],

    url: '/about.html#insights'

  },



  // ── CAREERS ────────────────────────────────────

  { keywords: [

      'career','careers','jobs','job','hiring',

      'vacancy','vacancies','work with us','join us',

      'join pulse','employment','apply','opening'

    ],

    url: '/about.html#careers'

  },



  // ── INNOVATION & R&D ───────────────────────────

  { keywords: [

      'innovation','r&d','research and development',

      'research','development','technology','patent',

      'new product','pipeline','prototype'

    ],

    url: '/about.html#innovation'

  },



  // ── VISION & MISSION ───────────────────────────

  { keywords: [

      'vision','mission','values','our vision',

      'our mission','purpose','goal','objective'

    ],

    url: '/about.html#vision'

  },



  // ── PRIVACY & LEGAL ────────────────────────────

  { keywords: [

      'privacy','privacy policy','data protection',

      'gdpr','personal data','data collection'

    ],

    url: '/privacy-policy.html'

  },

  { keywords: [

      'terms','terms and conditions','terms of use',

      'legal','agreement','conditions','disclaimer'

    ],

    url: '/terms-and-conditions.html'

  },



  // ── INVESTORS ──────────────────────────────────

  { keywords: [

      'investor','investors','investment','funding',

      '3one4','incubate fund','stride ventures',

      'seed round','raise','fundraise','capital'

    ],

    url: '/about.html'

  },



  // ── DISTRIBUTORS / PARTNERS ────────────────────

  { keywords: [

      'distributor','distributors','dealer','partner',

      'partnership','reseller','channel','franchise',

      'become a distributor','distribution'

    ],

    url: '/#contact'

  },



  // ── GENERAL HOME ───────────────────────────────

  { keywords: [

      'home','homepage','main page','pulse','pulseio',

      'pulse medical','pulse website','back to home'

    ],

    url: '/'

  }

];



// ── SEARCH HANDLER ─────────────────────────────

function handleSearch(query) {
  const q = query.trim().toLowerCase();
  if (!q) return;

  const stem = q.length >= 4 ? q.slice(0, Math.min(q.length, 6)) : q;
  const match = searchMap.find(item =>
    item.keywords.some(k => {
      const kl = k.toLowerCase();
      return q.includes(kl) || kl.includes(q) || (q.length >= 4 && kl.indexOf(stem) !== -1);
    })
  );

  if (match) {
    window.location.href = match.url;
  } else {
    if (typeof suggestBox !== 'undefined') {
      suggestBox.innerHTML = '<div style="padding:14px 16px;color:#888;font-size:14px;">No matching products found. Try a different term.</div>';
      suggestBox.style.display = 'block';
    }
  }
}



// ── WIRE TO BOTH DESKTOP & MOBILE ──────────────

// Desktop search input

const desktopSearch = document.getElementById('nav-search-input');

if (desktopSearch) {

  desktopSearch.addEventListener('keydown', function(e) {

    if (e.key === 'Enter') handleSearch(this.value);

  });

}



// Mobile search icon + overlay

const mobSearchBtn = document.getElementById('mob-search-btn');

const mobSearchOverlay = document.getElementById('mob-search-overlay');

const mobSearchInput = document.getElementById('mob-search-input');

const mobSearchClose = document.getElementById('mob-search-close');



if (mobSearchBtn && mobSearchOverlay) {

  mobSearchBtn.addEventListener('click', () => {

    mobSearchOverlay.classList.add('open');

    setTimeout(() => { if (mobSearchInput) mobSearchInput.focus(); }, 100);

  });

}

if (mobSearchClose && mobSearchOverlay) {

  mobSearchClose.addEventListener('click', () => {

    mobSearchOverlay.classList.remove('open');

    if (mobSearchInput) mobSearchInput.value = '';

  });

}

if (mobSearchInput) {

  mobSearchInput.addEventListener('keydown', function(e) {

    if (e.key === 'Enter') {

      handleSearch(this.value);

      mobSearchOverlay.classList.remove('open');

    }

    if (e.key === 'Escape') {

      mobSearchOverlay.classList.remove('open');

      this.value = '';

    }

  });

}



        if (hamburger && mobileMenu) {

            hamburger.addEventListener('click', () => {

                mobileMenu.classList.toggle('open');

            });

        }

        if (mobileClose && mobileMenu) {

            mobileClose.addEventListener('click', () => {

                mobileMenu.classList.remove('open');

            });

        }

        const mobileLinks = mobileMenu.querySelectorAll('a');

        mobileLinks.forEach(link => {

            link.addEventListener('click', () => {

                mobileMenu.classList.remove('open');

            });

        });



        // ── Inline Search Bar ──

        // Mobile Products Accordion

        const mobProductsToggle = document.getElementById('mob-products-toggle');

        const mobProductsMenu = document.getElementById('mobProductsMenu');

        if (mobProductsToggle && mobProductsMenu) {

            mobProductsToggle.addEventListener('click', (e) => {

                e.stopPropagation();

                const isOpen = mobProductsMenu.classList.contains('open');

                mobProductsMenu.classList.toggle('open');

                mobProductsToggle.setAttribute('aria-expanded', String(!isOpen));

                const chevron = mobProductsToggle.querySelector('.mob-chevron');

                if (chevron) chevron.style.transform = isOpen ? 'rotate(0deg)' : 'rotate(180deg)';

            });

        }



        const searchBtn = document.getElementById('nav-search-btn');

        const searchBar = document.getElementById('nav-search-bar');

        const searchInput = document.getElementById('nav-search-input');

        const searchClose = document.getElementById('nav-search-close');



        if (searchBtn && searchBar) {

            searchBtn.addEventListener('click', (e) => {

                e.preventDefault();

                e.stopPropagation();

                searchBar.classList.toggle('open');

                if (searchBar.classList.contains('open')) {

                    searchInput.focus();

                }

            });



            if (searchClose) {

                searchClose.addEventListener('click', () => {

                    searchBar.classList.remove('open');

                    searchInput.value = '';

                });

            }



            document.addEventListener('keydown', (e) => {

                if (e.key === 'Escape' && searchBar.classList.contains('open')) {

                    searchBar.classList.remove('open');

                    searchInput.value = '';

                }

            });

        }

        

        // Hover image swap in product dropdown

        document.querySelectorAll('.dropdown-product-link').forEach(link => {

          link.addEventListener('mouseenter', function () {

            const img   = document.querySelector('.featured-product-img');

            const label = document.querySelector('.featured-product-label');

            const fcLink = document.querySelector('.fc-link');

            if (img   && this.dataset.image) img.src         = this.dataset.image;
            if (img && this.dataset.label) img.alt = this.dataset.label;

            if (label && this.dataset.label) label.textContent = this.dataset.label;

            if (fcLink) fcLink.href = this.getAttribute('href');

          });

        });



        // Contact Modal
        const contactOverlay = document.getElementById('contact-modal-overlay');

        // Auto-open contact modal on product pages
        if (document.body && document.body.hasAttribute('data-product-page')) {
          var h1El = document.querySelector('h1');
          var cfProductName = document.getElementById('cf-product-name');
          if (h1El && cfProductName) {
            cfProductName.textContent = h1El.innerText || h1El.textContent;
          }
          setTimeout(function() {
            if (contactOverlay) contactOverlay.classList.add('open');
          }, 1000);
        }

        const contactClose = document.getElementById('contact-modal-close');

        const cfSubmit = document.getElementById('cf-submit');

        const contactSuccess = document.getElementById('contact-success');

        const contactFormFields = document.getElementById('contact-form-fields');



        // Close modal

        if (contactClose) {

          contactClose.addEventListener('click', () => contactOverlay.classList.remove('open'));

        }

        contactOverlay.addEventListener('click', (e) => {

          if (e.target === contactOverlay) contactOverlay.classList.remove('open');

        });



        // Submit form

        if (cfSubmit) {

          cfSubmit.addEventListener('click', () => {

            const name = document.getElementById('cf-name').value.trim();

            const contact = document.getElementById('cf-contact').value.trim();





            if (!name || !contact) {

              alert('Please fill all fields.');

              return;

            }



            // Save to Google Sheets

            const pageProduct = document.title.replace(' | Pulse','').replace(' | Pulse Medical','').trim();
            const formData2 = new FormData();
            formData2.append('payload', JSON.stringify({ formType: 'contact', name: name, contact: contact, product: pageProduct, source: 'Contact Us Form' }));
            if (window.PulsePublic && window.PulsePublic.submitContact) window.PulsePublic.submitContact({ name: name, contact: contact, product: pageProduct });








            fetch('https://script.google.com/macros/s/AKfycbzglVLuVMPcXPwyK-fsUyNb0Uk0xqrMv-BPQHxT4jZJ72LEzVFZOxZB5e8umfJ7XTQpAQ/exec', {

              method: 'POST',

              body: formData2,
              mode: 'no-cors'


            });



            // Build WhatsApp message

            const msg = `Hi PULSE! I'm ${name}. My contact is ${contact}. I'd like to know more about your products.`;

            const waUrl = `https://wa.me/919071101108?text=${encodeURIComponent(msg)}`;

            document.getElementById('cf-whatsapp-btn').href = waUrl;



            // Show success

            contactFormFields.classList.add('hide');

            contactSuccess.classList.add('show');

          });

        }

    }


  function setupSuggestions(searchInput) {
    if (!searchInput) return;

    var suggestBox = document.createElement('div');
    suggestBox.className = 'search-suggestions-instance';
    suggestBox.style.cssText = 'position:absolute;top:100%;left:0;right:0;background:#fff;border:1px solid #e2e8f0;border-radius:8px;box-shadow:0 8px 24px rgba(0,0,0,0.12);z-index:99999;max-height:320px;overflow-y:auto;display:none;min-width:280px;';
    document.body.appendChild(suggestBox);

    function positionSuggestBox() {
      var rect = searchInput.getBoundingClientRect();
      suggestBox.style.position = 'fixed';
      suggestBox.style.top = (rect.bottom + 4) + 'px';
      suggestBox.style.left = rect.left + 'px';
      suggestBox.style.width = rect.width + 'px';
      suggestBox.style.zIndex = '999999';
    }

    function getSuggestions(query) {
      if (!query || query.length < 2) return [];
      var q = query.toLowerCase().trim();
      var results = [];
      var seen = {};
      if (typeof searchMap !== 'undefined') {
        searchMap.forEach(function(entry) {
          var matched = false;
          var label = '';
          if (entry.keywords) {
            entry.keywords.forEach(function(k) {
              var kl = k.toLowerCase();
              var stem = q.length >= 4 ? q.slice(0, Math.min(q.length, 6)) : q;
              if ((kl.indexOf(q) !== -1 || (q.length >= 4 && kl.indexOf(stem) !== -1)) && !matched) {
                matched = true;
                label = k.charAt(0).toUpperCase() + k.slice(1);
              }
            });
          }
          if (matched && !seen[entry.url]) {
            seen[entry.url] = true;
            results.push({ label: label, url: entry.url });
          }
        });
      }
      return results.slice(0, 6);
    }

    function renderSuggestions(query) {
      var items = getSuggestions(query);
      if (!items.length) { suggestBox.style.display = 'none'; return; }
      suggestBox.innerHTML = '';
      items.forEach(function(item) {
        var div = document.createElement('div');
        div.style.cssText = 'padding:10px 16px;cursor:pointer;font-size:14px;color:#0d1b2a;display:flex;align-items:center;gap:8px;border-bottom:1px solid #f0f0f0;';
        div.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="#9ca3af" stroke-width="2" style="width:14px;height:14px;flex-shrink:0;"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>' + item.label;
        div.addEventListener('mouseenter', function(){ this.style.background='#f8f9fc'; });
        div.addEventListener('mouseleave', function(){ this.style.background=''; });
        div.addEventListener('mousedown', function(e){
          e.preventDefault();
          window.location.href = item.url;
        });
        suggestBox.appendChild(div);
      });
      positionSuggestBox();
      suggestBox.style.display = 'block';
    }

    searchInput.addEventListener('input', function() {
      renderSuggestions(this.value);
    });
    searchInput.addEventListener('keydown', function(e) {
      if (e.key === 'Escape') { suggestBox.style.display = 'none'; }
    });
    document.addEventListener('click', function(e) {
      if (!suggestBox.contains(e.target) && e.target !== searchInput) {
        suggestBox.style.display = 'none';
      }
    });
    searchInput.addEventListener('focus', function() {
      if (this.value.length >= 2) renderSuggestions(this.value);
    });
  }

  setupSuggestions(document.getElementById('nav-search-input'));
  setupSuggestions(document.getElementById('mob-search-input'));
});


/* Lead click tracking (GA4): WhatsApp, phone and email links anywhere on the site.
   Mark whatsapp_click, phone_click and email_click as key events in GA4 > Admin > Events. */
(function () {
  if (window.__pulseLeadTracking) return;
  window.__pulseLeadTracking = true;
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a || !window.gtag) return;
    var href = a.getAttribute('href') || '';
    var name = null;
    if (/wa\.me|api\.whatsapp\.com|whatsapp:\/\//i.test(href)) name = 'whatsapp_click';
    else if (/^tel:/i.test(href)) name = 'phone_click';
    else if (/^mailto:/i.test(href)) name = 'email_click';
    if (!name) return;
    var label = (a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 80);
    gtag('event', name, { page_path: location.pathname, link_text: label, link_url: href.slice(0, 200) });
  }, true);
})();
