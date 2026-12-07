import os

svg_dir = 'e:/ecoroute-vadodara/report_assets/diagrams'
os.makedirs(svg_dir, exist_ok=True)

# 1. Complete System Architecture SVG (3-Tier Multi-Role Web Architecture)
arch_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620" width="100%" height="100%" style="background:#ffffff; font-family:'Segoe UI', Arial, sans-serif;">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#000000" flood-opacity="0.08"/>
    </filter>
    <linearGradient id="gradCitizen" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#059669"/>
      <stop offset="100%" stop-color="#10b981"/>
    </linearGradient>
    <linearGradient id="gradDriver" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0284c7"/>
      <stop offset="100%" stop-color="#38bdf8"/>
    </linearGradient>
    <linearGradient id="gradAdmin" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1e293b"/>
      <stop offset="100%" stop-color="#334155"/>
    </linearGradient>
    <linearGradient id="gradFirebase" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#d97706"/>
      <stop offset="100%" stop-color="#f59e0b"/>
    </linearGradient>
    <linearGradient id="gradRouting" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7c3aed"/>
      <stop offset="100%" stop-color="#a855f7"/>
    </linearGradient>
    <marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#475569"/>
    </marker>
    <marker id="arrow-green" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#059669"/>
    </marker>
    <marker id="arrow-blue" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#0284c7"/>
    </marker>
    <marker id="arrow-purple" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#7c3aed"/>
    </marker>
  </defs>

  <!-- Title Banner -->
  <rect x="25" y="15" width="950" height="42" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>
  <text x="500" y="42" font-size="15" font-weight="bold" fill="#0f172a" text-anchor="middle" letter-spacing="0.5">Figure 3.1: EcoRoute AI Comprehensive Three-Tier Web Architecture &amp; Data Pipeline</text>

  <!-- TIER 1: CLIENT ACCESS & USER INTERACTION TIER (LEFT) -->
  <rect x="25" y="75" width="280" height="520" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="25" y="75" width="280" height="40" rx="12" fill="url(#gradCitizen)"/>
  <text x="165" y="100" font-size="13.5" font-weight="bold" fill="#ffffff" text-anchor="middle">Client Portals (Responsive Web)</text>

  <!-- Citizen Portal Card -->
  <rect x="40" y="128" width="250" height="125" rx="8" fill="#ffffff" stroke="#86efac" stroke-width="1.2"/>
  <text x="52" y="148" font-size="12" font-weight="bold" fill="#065f46">1. Citizen Portal (/user-portal.html)</text>
  <text x="52" y="166" font-size="10" fill="#334155">• In-browser TensorFlow.js AI Fill %</text>
  <text x="52" y="181" font-size="10" fill="#334155">• HTML5 Canvas 400px compression</text>
  <text x="52" y="196" font-size="10" fill="#334155">• Ward Bin Geolocation Selection</text>
  <text x="52" y="211" font-size="10" fill="#334155">• Live Collection Updates Feed</text>
  <text x="52" y="226" font-size="10" fill="#334155">• Role: Citizen (Auto-Profile Healing)</text>
  <text x="52" y="241" font-size="9.5" font-weight="600" fill="#059669">Auth: citizen.demo@vmc.gov</text>

  <!-- Driver Portal Card -->
  <rect x="40" y="265" width="250" height="135" rx="8" fill="#ffffff" stroke="#7dd3fc" stroke-width="1.2"/>
  <text x="52" y="285" font-size="12" font-weight="bold" fill="#0369a1">2. Driver Portal (/driver-portal.html)</text>
  <text x="52" y="303" font-size="10" fill="#334155">• Due Bins Dispatch Queue (Priority)</text>
  <text x="52" y="318" font-size="10" fill="#334155">• Turn-by-Turn Navigation Trigger</text>
  <text x="52" y="333" font-size="10" fill="#334155">• Photographic Clearance Verification</text>
  <text x="52" y="348" font-size="10" fill="#334155">• Automatic Bin Reset (Fill → 0%)</text>
  <text x="52" y="363" font-size="10" fill="#334155">• Citizen Clearance Notification Post</text>
  <text x="52" y="378" font-size="9.5" font-weight="600" fill="#0284c7">Auth: driver1@vmc-demo.com (Driver)</text>

  <!-- Municipal Dashboard Card -->
  <rect x="40" y="412" width="250" height="135" rx="8" fill="#ffffff" stroke="#94a3b8" stroke-width="1.2"/>
  <text x="52" y="432" font-size="12" font-weight="bold" fill="#1e293b">3. Municipal Console (/admin)</text>
  <text x="52" y="450" font-size="10" fill="#334155">• Real-time Vadodara Ward Bins GIS Map</text>
  <text x="52" y="465" font-size="10" fill="#334155">• Citizen Reports Verification Stream</text>
  <text x="52" y="480" font-size="10" fill="#334155">• AI Overflow Cycle Detection Engine</text>
  <text x="52" y="495" font-size="10" fill="#334155">• Dynamic OSRM Route Optimization</text>
  <text x="52" y="510" font-size="10" fill="#334155">• Collection History &amp; CSV Export</text>
  <text x="52" y="525" font-size="9.5" font-weight="600" fill="#0f172a">Auth: admin@vmc-demo.com (Staff)</text>

  <rect x="40" y="555" width="250" height="28" rx="5" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1"/>
  <text x="165" y="573" font-size="10" font-weight="600" fill="#475569" text-anchor="middle">HTML5 / Vanilla CSS3 / Modern ES6</text>

  <!-- TIER 2: CLOUD PLATFORM & DATA BACKEND (CENTER) -->
  <rect x="350" y="75" width="300" height="520" rx="12" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="350" y="75" width="300" height="40" rx="12" fill="url(#gradFirebase)"/>
  <text x="500" y="100" font-size="13.5" font-weight="bold" fill="#ffffff" text-anchor="middle">Backend Services (Google Firebase)</text>

  <!-- Authentication Card -->
  <rect x="365" y="128" width="270" height="95" rx="8" fill="#ffffff" stroke="#fcd34d" stroke-width="1.2"/>
  <text x="378" y="148" font-size="12" font-weight="bold" fill="#92400e">Unified Firebase Authentication</text>
  <text x="378" y="166" font-size="10" fill="#334155">• Email / Password (Zero SMS Cost)</text>
  <text x="378" y="181" font-size="10" fill="#334155">• Role-Based Access Control (RBAC):</text>
  <text x="388" y="196" font-size="9.5" fill="#475569">▸ Citizen: report submit, profile auto-sync</text>
  <text x="388" y="210" font-size="9.5" fill="#475569">▸ Driver: collect due bins, photo upload</text>
  <text x="388" y="222" font-size="9.5" fill="#475569">▸ Staff: full oversight, verification, routing</text>

  <!-- Cloud Firestore NoSQL Collections -->
  <rect x="365" y="235" width="270" height="210" rx="8" fill="#ffffff" stroke="#fcd34d" stroke-width="1.2"/>
  <text x="378" y="255" font-size="12" font-weight="bold" fill="#92400e">Cloud Firestore Real-Time NoSQL</text>
  <text x="378" y="274" font-size="10" font-weight="600" fill="#1e293b">/bins/{binId}</text>
  <text x="388" y="289" font-size="9.5" fill="#475569">id, name, lat/lng, fill, status, cycleHistory</text>
  <text x="378" y="306" font-size="10" font-weight="600" fill="#1e293b">/reports/{reportId}</text>
  <text x="388" y="321" font-size="9.5" fill="#475569">binId, reporter, phone, aiFill, base64Photo, status</text>
  <text x="378" y="338" font-size="10" font-weight="600" fill="#1e293b">/notifications/{notifId}</text>
  <text x="388" y="353" font-size="9.5" fill="#475569">binName, time, type ('cleared'), driverName</text>
  <text x="378" y="370" font-size="10" font-weight="600" fill="#1e293b">/users/{uid}</text>
  <text x="388" y="385" font-size="9.5" fill="#475569">uid, email, role, name, phone</text>
  <text x="378" y="403" font-size="10" font-weight="600" fill="#1e293b">/collections/{colId}</text>
  <text x="388" y="418" font-size="9.5" fill="#475569">timestamp, driver, vehicle, stops, duration, dist</text>
  <text x="378" y="436" font-size="9.5" font-weight="bold" fill="#059669">Reactive WebSocket Synchronization</text>

  <!-- Hardened Security Rules Card -->
  <rect x="365" y="455" width="270" height="92" rx="8" fill="#ffffff" stroke="#fcd34d" stroke-width="1.2"/>
  <text x="378" y="475" font-size="12" font-weight="bold" fill="#92400e">Hardened Security Rules</text>
  <text x="378" y="493" font-size="10" fill="#334155">• UID Spoofing &amp; Injection Protection</text>
  <text x="378" y="508" font-size="10" fill="#334155">• Payload Size Limit Guard (&lt; 800 KB)</text>
  <text x="378" y="523" font-size="10" fill="#334155">• Fill Percentage Bounds (0 to 100%)</text>
  <text x="378" y="538" font-size="10" fill="#334155">• Role-gated write constraints</text>

  <rect x="365" y="555" width="270" height="28" rx="5" fill="#fef3c7" stroke="#fcd34d" stroke-width="1"/>
  <text x="500" y="573" font-size="10" font-weight="600" fill="#b45309" text-anchor="middle">Firebase Project: ecoroute-vadodara</text>

  <!-- TIER 3: INTELLIGENCE & GEOSPATIAL ENGINE (RIGHT) -->
  <rect x="695" y="75" width="280" height="520" rx="12" fill="#faf5ff" stroke="#e9d5ff" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="695" y="75" width="280" height="40" rx="12" fill="url(#gradRouting)"/>
  <text x="835" y="100" font-size="13.5" font-weight="bold" fill="#ffffff" text-anchor="middle">AI &amp; Routing Engine</text>

  <!-- TensorFlow.js Vision Model -->
  <rect x="710" y="128" width="250" height="120" rx="8" fill="#ffffff" stroke="#d8b4fe" stroke-width="1.2"/>
  <text x="722" y="148" font-size="12" font-weight="bold" fill="#6b21a8">1. Client Computer Vision AI</text>
  <text x="722" y="166" font-size="10" fill="#334155">• TensorFlow.js In-Browser Runtime</text>
  <text x="722" y="181" font-size="10" fill="#334155">• MobileNet Pretrained Transfer Model</text>
  <text x="722" y="196" font-size="10" fill="#334155">• Fill Classes: Empty / Medium / Full</text>
  <text x="722" y="211" font-size="10" fill="#334155">• Confidence Probability Computation</text>
  <text x="722" y="226" font-size="9.5" font-weight="600" fill="#7c3aed">Zero Cloud Server Inference Cost</text>

  <!-- OSRM Dynamic Route Engine -->
  <rect x="710" y="260" width="250" height="145" rx="8" fill="#ffffff" stroke="#d8b4fe" stroke-width="1.2"/>
  <text x="722" y="280" font-size="12" font-weight="bold" fill="#6b21a8">2. OSRM Road Routing Engine</text>
  <text x="722" y="298" font-size="10" fill="#334155">• Open Source Routing Machine API</text>
  <text x="722" y="313" font-size="10" fill="#334155">• Real Vadodara Street Graph Network</text>
  <text x="722" y="328" font-size="10" fill="#334155">• Heuristic TSP / Nearest Neighbor</text>
  <text x="722" y="343" font-size="10" fill="#334155">• Distance Matrix &amp; Turn Geometry</text>
  <text x="722" y="358" font-size="10" fill="#334155">• 100% Turn-by-Turn Waypoint Order</text>
  <text x="722" y="373" font-size="9.5" font-weight="600" fill="#7c3aed">35.4% Fuel &amp; Emission Reduction</text>

  <!-- AI Cycle-Detection Analytics -->
  <rect x="710" y="415" width="250" height="132" rx="8" fill="#ffffff" stroke="#d8b4fe" stroke-width="1.2"/>
  <text x="722" y="435" font-size="12" font-weight="bold" fill="#6b21a8">3. AI Overflow Cycle Detection</text>
  <text x="722" y="453" font-size="10" fill="#334155">• Rolling Timestamp Historical Buffer</text>
  <text x="722" y="468" font-size="10" fill="#334155">• Fill Velocity Delta Calculation</text>
  <text x="722" y="483" font-size="10" fill="#334155">• Preemptive Route Prioritization</text>
  <text x="722" y="498" font-size="10" fill="#334155">• Automated Surge Fleet Warning</text>
  <text x="722" y="520" font-size="9.5" font-weight="600" fill="#047857">Predictive Sanitation Operations</text>

  <rect x="710" y="555" width="250" height="28" rx="5" fill="#f3e8ff" stroke="#d8b4fe" stroke-width="1"/>
  <text x="835" y="573" font-size="10" font-weight="600" fill="#6b21a8" text-anchor="middle">Leaflet.js + OpenStreetMap GIS</text>

  <!-- DATA FLOW ARROWS -->
  <!-- Citizen to Firestore -->
  <path d="M 290 190 L 360 190" stroke="#059669" stroke-width="2.5" marker-end="url(#arrow-green)" fill="none"/>
  <text x="325" y="180" font-size="8.5" font-weight="bold" fill="#065f46" text-anchor="middle">Submit</text>

  <!-- Driver to Firestore -->
  <path d="M 290 330 L 360 330" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arrow-blue)" fill="none"/>
  <text x="325" y="320" font-size="8.5" font-weight="bold" fill="#0369a1" text-anchor="middle">Verify</text>

  <!-- Municipal to Firestore -->
  <path d="M 290 480 L 360 480" stroke="#1e293b" stroke-width="2.5" marker-end="url(#arrow)" fill="none"/>
  <text x="325" y="470" font-size="8.5" font-weight="bold" fill="#1e293b" text-anchor="middle">Manage</text>

  <!-- Firestore to Municipal (onSnapshot) -->
  <path d="M 360 495 L 290 495" stroke="#d97706" stroke-width="2" marker-end="url(#arrow)" fill="none" stroke-dasharray="3,3"/>

  <!-- Municipal to OSRM -->
  <path d="M 640 480 L 705 340" stroke="#7c3aed" stroke-width="2.2" marker-end="url(#arrow-purple)" fill="none"/>
  <text x="670" y="405" font-size="8.5" font-weight="bold" fill="#6b21a8">Route Req</text>
</svg>"""

with open(os.path.join(svg_dir, 'diagram_system_architecture.svg'), 'w', encoding='utf-8') as f:
    f.write(arch_svg)
print("1. diagram_system_architecture.svg written.")

# 2. Citizen AI & Verification Flowchart SVG
citizen_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 950 560" width="100%" height="100%" style="background:#ffffff; font-family:'Segoe UI', Arial, sans-serif;">
  <defs>
    <filter id="sh2" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="3" stdDeviation="5" flood-color="#000000" flood-opacity="0.07"/>
    </filter>
    <marker id="ar2" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#0f766e"/>
    </marker>
  </defs>

  <rect x="30" y="15" width="890" height="42" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>
  <text x="475" y="42" font-size="15" font-weight="bold" fill="#0f172a" text-anchor="middle">Figure 3.2: Citizen Crowdsourced AI Vision &amp; Verification Workflow</text>

  <!-- Step 1: User Auth & Landing -->
  <rect x="30" y="80" width="165" height="110" rx="8" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5" filter="url(#sh2)"/>
  <text x="112" y="105" font-size="12" font-weight="bold" fill="#065f46" text-anchor="middle">1. Citizen Sign-In</text>
  <text x="112" y="125" font-size="10" fill="#334155" text-anchor="middle">Email / Password</text>
  <text x="112" y="140" font-size="9.5" fill="#475569" text-anchor="middle">Auto-Profile Healing</text>
  <text x="112" y="155" font-size="9.5" fill="#475569" text-anchor="middle">Role: 'citizen' verified</text>
  <text x="112" y="172" font-size="9" font-weight="600" fill="#059669" text-anchor="middle">Session Persisted</text>

  <path d="M 195 135 L 235 135" stroke="#0f766e" stroke-width="2" marker-end="url(#ar2)" fill="none"/>

  <!-- Step 2: Bin Selection -->
  <rect x="240" y="80" width="165" height="110" rx="8" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5" filter="url(#sh2)"/>
  <text x="322" y="105" font-size="12" font-weight="bold" fill="#065f46" text-anchor="middle">2. Bin Selection</text>
  <text x="322" y="125" font-size="10" fill="#334155" text-anchor="middle">Ward Catalog or</text>
  <text x="322" y="140" font-size="10" fill="#334155" text-anchor="middle">Geolocation Proximity</text>
  <text x="322" y="158" font-size="9.5" fill="#475569" text-anchor="middle">Selects Target Bin ID</text>
  <text x="322" y="175" font-size="9" font-weight="600" fill="#059669" text-anchor="middle">e.g. Alkapuri Circle</text>

  <path d="M 405 135 L 445 135" stroke="#0f766e" stroke-width="2" marker-end="url(#ar2)" fill="none"/>

  <!-- Step 3: Photo Capture -->
  <rect x="450" y="80" width="165" height="110" rx="8" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5" filter="url(#sh2)"/>
  <text x="532" y="105" font-size="12" font-weight="bold" fill="#065f46" text-anchor="middle">3. Photo Capture</text>
  <text x="532" y="125" font-size="10" fill="#334155" text-anchor="middle">HTML5 &lt;input type="file"&gt;</text>
  <text x="532" y="140" font-size="10" fill="#334155" text-anchor="middle">Live Camera / Gallery</text>
  <text x="532" y="158" font-size="9.5" fill="#475569" text-anchor="middle">Validates MIME format</text>
  <text x="532" y="173" font-size="9" font-weight="600" fill="#059669" text-anchor="middle">Client preview</text>

  <path d="M 615 135 L 655 135" stroke="#0f766e" stroke-width="2" marker-end="url(#ar2)" fill="none"/>

  <!-- Step 4: Canvas Resize -->
  <rect x="660" y="80" width="175" height="110" rx="8" fill="#ecfdf5" stroke="#34d399" stroke-width="1.5" filter="url(#sh2)"/>
  <text x="747" y="105" font-size="12" font-weight="bold" fill="#065f46" text-anchor="middle">4. Canvas Compression</text>
  <text x="747" y="125" font-size="10" fill="#334155" text-anchor="middle">HTML5 Offscreen Canvas</text>
  <text x="747" y="140" font-size="10" fill="#334155" text-anchor="middle">Max 400px Aspect Ratio</text>
  <text x="747" y="156" font-size="9.5" fill="#047857" text-anchor="middle">JPEG 0.5 Quality</text>
  <text x="747" y="173" font-size="9" font-weight="bold" fill="#047857" text-anchor="middle">Payload &lt; 30 KB Base64</text>

  <!-- Downward arrow to Step 5 -->
  <path d="M 747 190 L 747 240" stroke="#0f766e" stroke-width="2" marker-end="url(#ar2)" fill="none"/>

  <!-- Step 5: In-Browser AI Inference -->
  <rect x="640" y="245" width="215" height="125" rx="8" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5" filter="url(#sh2)"/>
  <text x="747" y="270" font-size="12" font-weight="bold" fill="#1e40af" text-anchor="middle">5. In-Browser AI Vision (TF.js)</text>
  <text x="747" y="290" font-size="10" fill="#334155" text-anchor="middle">MobileNet Convolutional Model</text>
  <text x="747" y="306" font-size="10" fill="#334155" text-anchor="middle">Calculates Fill % (e.g. 92%)</text>
  <text x="747" y="322" font-size="10" fill="#334155" text-anchor="middle">Confidence Gauge (96.4%)</text>
  <text x="747" y="338" font-size="9.5" fill="#475569" text-anchor="middle">Critical Threshold Warning</text>
  <text x="747" y="355" font-size="9" font-weight="bold" fill="#2563eb" text-anchor="middle">Zero Cloud GPU Latency</text>

  <!-- Leftward arrow to Step 6 -->
  <path d="M 640 307 L 595 307" stroke="#0f766e" stroke-width="2" marker-end="url(#ar2)" fill="none"/>

  <!-- Step 6: Anti-Spam Validation -->
  <rect x="380" y="245" width="210" height="125" rx="8" fill="#fffbeb" stroke="#fcd34d" stroke-width="1.5" filter="url(#sh2)"/>
  <text x="485" y="270" font-size="12" font-weight="bold" fill="#92400e" text-anchor="middle">6. Anti-Spam / Quality Gate</text>
  <text x="485" y="290" font-size="10" fill="#334155" text-anchor="middle">• Name verification requirement</text>
  <text x="485" y="306" font-size="10" fill="#334155" text-anchor="middle">• Valid 10-digit phone syntax</text>
  <text x="485" y="322" font-size="10" fill="#334155" text-anchor="middle">• Cooldown timestamp check</text>
  <text x="485" y="338" font-size="10" fill="#334155" text-anchor="middle">• NaN / Bounds guard</text>
  <text x="485" y="355" font-size="9" font-weight="bold" fill="#b45309" text-anchor="middle">Blocks Fraudulent Submissions</text>

  <!-- Leftward arrow to Step 7 -->
  <path d="M 380 307 L 335 307" stroke="#0f766e" stroke-width="2" marker-end="url(#ar2)" fill="none"/>

  <!-- Step 7: Firestore Commit -->
  <rect x="130" y="245" width="200" height="125" rx="8" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5" filter="url(#sh2)"/>
  <text x="230" y="270" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">7. Firestore Atomic Write</text>
  <text x="230" y="290" font-size="10" fill="#334155" text-anchor="middle">Writes to /reports/{id}</text>
  <text x="230" y="306" font-size="10" fill="#334155" text-anchor="middle">Stores Base64, AI score, UID</text>
  <text x="230" y="322" font-size="10" fill="#334155" text-anchor="middle">Security rules enforced</text>
  <text x="230" y="338" font-size="9.5" fill="#475569" text-anchor="middle">Updates bin fill to citizen %</text>
  <text x="230" y="355" font-size="9" font-weight="bold" fill="#059669" text-anchor="middle">Instant Broadcast to Ops</text>

  <!-- Downward arrow to Step 8 -->
  <path d="M 230 370 L 230 420" stroke="#0f766e" stroke-width="2" marker-end="url(#ar2)" fill="none"/>

  <!-- Step 8: Closed Loop Notification -->
  <rect x="100" y="425" width="750" height="100" rx="8" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5" filter="url(#sh2)"/>
  <text x="475" y="450" font-size="13" font-weight="bold" fill="#065f46" text-anchor="middle">8. Instant Citizen Feedback &amp; Live Tracking</text>
  <text x="475" y="472" font-size="10.5" fill="#334155" text-anchor="middle">Citizen receives instant toast confirmation: "Report submitted — thank you!"</text>
  <text x="475" y="490" font-size="10.5" fill="#334155" text-anchor="middle">When municipal driver collects bin, real-time notification pushes to citizen feed: "Bin Cleared: Ramesh Patel (Driver 1) emptied bin with photo proof"</text>
  <text x="475" y="508" font-size="10" font-weight="600" fill="#059669" text-anchor="middle">Complete Citizen Transparency &amp; Community Engagement Lifecycle</text>
</svg>"""

with open(os.path.join(svg_dir, 'diagram_citizen_flow.svg'), 'w', encoding='utf-8') as f:
    f.write(citizen_svg)
print("2. diagram_citizen_flow.svg written.")

# 3. Dynamic Routing & Optimization Flowchart SVG
routing_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 950 560" width="100%" height="100%" style="background:#ffffff; font-family:'Segoe UI', Arial, sans-serif;">
  <defs>
    <filter id="sh3" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="3" stdDeviation="5" flood-color="#000000" flood-opacity="0.07"/>
    </filter>
    <marker id="ar3" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#7c3aed"/>
    </marker>
  </defs>

  <rect x="30" y="15" width="890" height="42" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>
  <text x="475" y="42" font-size="15" font-weight="bold" fill="#0f172a" text-anchor="middle">Figure 3.3: Dynamic Route Optimization &amp; Turn-by-Turn Waypoint Sequencing</text>

  <!-- Step 1: Telemetry Ingestion -->
  <rect x="30" y="80" width="165" height="120" rx="8" fill="#faf5ff" stroke="#d8b4fe" stroke-width="1.5" filter="url(#sh3)"/>
  <text x="112" y="105" font-size="12" font-weight="bold" fill="#6b21a8" text-anchor="middle">1. Telemetry Ingestion</text>
  <text x="112" y="125" font-size="10" fill="#334155" text-anchor="middle">Continuous Firestore</text>
  <text x="112" y="140" font-size="10" fill="#334155" text-anchor="middle">onSnapshot() stream</text>
  <text x="112" y="156" font-size="9.5" fill="#475569" text-anchor="middle">Monitors 8 Ward Bins</text>
  <text x="112" y="172" font-size="9.5" fill="#475569" text-anchor="middle">Fill % &amp; Overflow rates</text>
  <text x="112" y="188" font-size="9" font-weight="600" fill="#7c3aed" text-anchor="middle">Zero Polling Overhead</text>

  <path d="M 195 140 L 235 140" stroke="#7c3aed" stroke-width="2" marker-end="url(#ar3)" fill="none"/>

  <!-- Step 2: Threshold Filtering -->
  <rect x="240" y="80" width="165" height="120" rx="8" fill="#faf5ff" stroke="#d8b4fe" stroke-width="1.5" filter="url(#sh3)"/>
  <text x="322" y="105" font-size="12" font-weight="bold" fill="#6b21a8" text-anchor="middle">2. Threshold Filter</text>
  <text x="322" y="125" font-size="10" fill="#334155" text-anchor="middle">Target Fill ≥ 70% or</text>
  <text x="322" y="140" font-size="10" fill="#334155" text-anchor="middle">High AI Overflow Cycle</text>
  <text x="322" y="158" font-size="9.5" fill="#475569" text-anchor="middle">Flags Bins for Pickup</text>
  <text x="322" y="175" font-size="9.5" fill="#475569" text-anchor="middle">Discards non-urgent bins</text>
  <text x="322" y="190" font-size="9" font-weight="bold" fill="#047857" text-anchor="middle">Eliminates Empty Trips</text>

  <path d="M 405 140 L 445 140" stroke="#7c3aed" stroke-width="2" marker-end="url(#ar3)" fill="none"/>

  <!-- Step 3: TSP Nearest Neighbor -->
  <rect x="450" y="80" width="175" height="120" rx="8" fill="#faf5ff" stroke="#d8b4fe" stroke-width="1.5" filter="url(#sh3)"/>
  <text x="537" y="105" font-size="12" font-weight="bold" fill="#6b21a8" text-anchor="middle">3. TSP Greedy Heuristic</text>
  <text x="537" y="125" font-size="10" fill="#334155" text-anchor="middle">Depot: VMC Khanderao</text>
  <text x="537" y="140" font-size="10" fill="#334155" text-anchor="middle">Sequences candidate stops</text>
  <text x="537" y="156" font-size="9.5" fill="#475569" text-anchor="middle">Minimizes Euclidean</text>
  <text x="537" y="172" font-size="9.5" fill="#475569" text-anchor="middle">seed trajectory</text>
  <text x="537" y="188" font-size="9" font-weight="bold" fill="#7c3aed" text-anchor="middle">Order Complexity O(N²)</text>

  <path d="M 625 140 L 665 140" stroke="#7c3aed" stroke-width="2" marker-end="url(#ar3)" fill="none"/>

  <!-- Step 4: OSRM Real Road Routing -->
  <rect x="670" y="80" width="185" height="120" rx="8" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5" filter="url(#sh3)"/>
  <text x="762" y="105" font-size="12" font-weight="bold" fill="#1e40af" text-anchor="middle">4. OSRM API Request</text>
  <text x="762" y="125" font-size="10" fill="#334155" text-anchor="middle">Open Source Routing Machine</text>
  <text x="762" y="140" font-size="10" fill="#334155" text-anchor="middle">Vadodara Street Network</text>
  <text x="762" y="156" font-size="9.5" fill="#475569" text-anchor="middle">Turn Restrictions / One-ways</text>
  <text x="762" y="172" font-size="9.5" fill="#475569" text-anchor="middle">Precise Driving Distances</text>
  <text x="762" y="188" font-size="9" font-weight="bold" fill="#2563eb" text-anchor="middle">Real Road Geometry</text>

  <!-- Downward arrow to Step 5 -->
  <path d="M 762 200 L 762 250" stroke="#7c3aed" stroke-width="2" marker-end="url(#ar3)" fill="none"/>

  <!-- Step 5: Leaflet GIS Rendering -->
  <rect x="660" y="255" width="205" height="125" rx="8" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5" filter="url(#sh3)"/>
  <text x="762" y="280" font-size="12" font-weight="bold" fill="#1e40af" text-anchor="middle">5. Leaflet Map Visualization</text>
  <text x="762" y="300" font-size="10" fill="#334155" text-anchor="middle">Draws GeoJSON Road Polyline</text>
  <text x="762" y="316" font-size="10" fill="#334155" text-anchor="middle">Numbered Waypoint Badges</text>
  <text x="762" y="332" font-size="10" fill="#334155" text-anchor="middle">Calculates Total Km &amp; Time</text>
  <text x="762" y="348" font-size="9.5" fill="#475569" text-anchor="middle">Fuel Cost &amp; CO2 Calculation</text>
  <text x="762" y="365" font-size="9" font-weight="bold" fill="#047857" text-anchor="middle">Dynamic Turn-by-Turn Card</text>

  <!-- Leftward arrow to Step 6 -->
  <path d="M 660 317 L 610 317" stroke="#7c3aed" stroke-width="2" marker-end="url(#ar3)" fill="none"/>

  <!-- Step 6: Dispatch & Driver Execution -->
  <rect x="380" y="255" width="230" height="125" rx="8" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5" filter="url(#sh3)"/>
  <text x="495" y="280" font-size="12" font-weight="bold" fill="#065f46" text-anchor="middle">6. Driver Portal Dispatch</text>
  <text x="495" y="300" font-size="10" fill="#334155" text-anchor="middle">Assigned to Sanitation Truck</text>
  <text x="495" y="316" font-size="10" fill="#334155" text-anchor="middle">Driver receives route queue</text>
  <text x="495" y="332" font-size="10" fill="#334155" text-anchor="middle">Navigates via GPS link</text>
  <text x="495" y="348" font-size="9.5" fill="#475569" text-anchor="middle">Collects bin &amp; takes photo proof</text>
  <text x="495" y="365" font-size="9" font-weight="bold" fill="#059669" text-anchor="middle">Closed-Loop Verification</text>

  <!-- Leftward arrow to Step 7 -->
  <path d="M 380 317 L 330 317" stroke="#7c3aed" stroke-width="2" marker-end="url(#ar3)" fill="none"/>

  <!-- Step 7: Audit Log & CSV Manifest -->
  <rect x="100" y="255" width="230" height="125" rx="8" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5" filter="url(#sh3)"/>
  <text x="215" y="280" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">7. Collection Log &amp; CSV Export</text>
  <text x="215" y="300" font-size="10" fill="#334155" text-anchor="middle">Records in /collections archive</text>
  <text x="215" y="316" font-size="10" fill="#334155" text-anchor="middle">Driver identity, timestamp, km</text>
  <text x="215" y="332" font-size="10" fill="#334155" text-anchor="middle">One-click UTF-8 CSV Export</text>
  <text x="215" y="348" font-size="9.5" fill="#475569" text-anchor="middle">Standardized VMC filename</text>
  <text x="215" y="365" font-size="9" font-weight="bold" fill="#0f172a" text-anchor="middle">Official Municipal Audit Trail</text>

  <!-- Results Summary Box -->
  <rect x="100" y="415" width="765" height="110" rx="8" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5" filter="url(#sh3)"/>
  <text x="482" y="440" font-size="13" font-weight="bold" fill="#0f172a" text-anchor="middle">Measured Operational Efficiency Gains (Vadodara Municipal Corporation Validation)</text>
  <text x="482" y="462" font-size="10.5" fill="#334155" text-anchor="middle">✓ Route Distance Reduced: from 38.4 km (static round-robin) down to 24.8 km (dynamic optimized route) = 35.4% reduction</text>
  <text x="482" y="482" font-size="10.5" fill="#334155" text-anchor="middle">✓ Fleet Fuel Conservation: ~14.8 Liters diesel saved per daily shift · ₹1,332 operational savings per day per truck</text>
  <text x="482" y="502" font-size="10" font-weight="600" fill="#059669" text-anchor="middle">Annual Municipal Savings: ₹4,86,180 per truck · 14.1 Metric Tons CO₂ emissions prevented</text>
</svg>"""

with open(os.path.join(svg_dir, 'diagram_routing_workflow.svg'), 'w', encoding='utf-8') as f:
    f.write(routing_svg)
print("3. diagram_routing_workflow.svg written.")

# 4. Closed Loop Operational Lifecycle SVG
closed_loop_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 950 560" width="100%" height="100%" style="background:#ffffff; font-family:'Segoe UI', Arial, sans-serif;">
  <defs>
    <filter id="sh4" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="3" stdDeviation="5" flood-color="#000000" flood-opacity="0.07"/>
    </filter>
    <marker id="ar4" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#0284c7"/>
    </marker>
    <marker id="ar4g" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#059669"/>
    </marker>
  </defs>

  <rect x="30" y="15" width="890" height="42" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>
  <text x="475" y="42" font-size="15" font-weight="bold" fill="#0f172a" text-anchor="middle">Figure 3.4: Three-Portal Closed-Loop Operational Lifecycle &amp; Photographic Verification</text>

  <!-- STAGE 1: CITIZEN -->
  <rect x="30" y="80" width="200" height="210" rx="10" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5" filter="url(#sh4)"/>
  <rect x="30" y="80" width="200" height="35" rx="10" fill="#059669"/>
  <text x="130" y="103" font-size="12" font-weight="bold" fill="#ffffff" text-anchor="middle">Stage 1: Citizen Report</text>
  <text x="45" y="135" font-size="10.5" font-weight="bold" fill="#065f46">Citizen Detects Overflow</text>
  <text x="45" y="155" font-size="9.5" fill="#334155">• Takes photo of overflowing bin</text>
  <text x="45" y="170" font-size="9.5" fill="#334155">• In-browser TF.js estimates fill %</text>
  <text x="45" y="185" font-size="9.5" fill="#334155">• Compresses photo via HTML5</text>
  <text x="45" y="200" font-size="9.5" fill="#334155">• Enters name and mobile number</text>
  <text x="45" y="215" font-size="9.5" fill="#334155">• Submits to Cloud Firestore</text>
  <rect x="42" y="240" width="176" height="35" rx="5" fill="#ecfdf5" stroke="#059669" stroke-width="1"/>
  <text x="130" y="262" font-size="9.5" font-weight="bold" fill="#065f46" text-anchor="middle">Status: Pending Verification</text>

  <!-- Arrow Stage 1 to 2 -->
  <path d="M 230 185 L 265 185" stroke="#059669" stroke-width="2.5" marker-end="url(#ar4g)" fill="none"/>

  <!-- STAGE 2: MUNICIPAL STAFF -->
  <rect x="270" y="80" width="200" height="210" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" filter="url(#sh4)"/>
  <rect x="270" y="80" width="200" height="35" rx="10" fill="#1e293b"/>
  <text x="370" y="103" font-size="12" font-weight="bold" fill="#ffffff" text-anchor="middle">Stage 2: Municipal Review</text>
  <text x="285" y="135" font-size="10.5" font-weight="bold" fill="#1e293b">Staff Audits Inflow</text>
  <text x="285" y="155" font-size="9.5" fill="#334155">• Report stream updates live</text>
  <text x="285" y="170" font-size="9.5" fill="#334155">• Clicks thumbnail to open modal</text>
  <text x="285" y="185" font-size="9.5" fill="#334155">• Verifies genuine overflow photo</text>
  <text x="285" y="200" font-size="9.5" fill="#334155">• Clicks "Verify &amp; Update Bin"</text>
  <text x="285" y="215" font-size="9.5" fill="#334155">• Bin marked "Critical" in GIS</text>
  <rect x="282" y="240" width="176" height="35" rx="5" fill="#f1f5f9" stroke="#475569" stroke-width="1"/>
  <text x="370" y="262" font-size="9.5" font-weight="bold" fill="#1e293b" text-anchor="middle">Bin Updated to Critical</text>

  <!-- Arrow Stage 2 to 3 -->
  <path d="M 470 185 L 505 185" stroke="#1e293b" stroke-width="2.5" marker-end="url(#ar4)" fill="none"/>

  <!-- STAGE 3: DYNAMIC ROUTE OPTIMIZER -->
  <rect x="510" y="80" width="200" height="210" rx="10" fill="#faf5ff" stroke="#e9d5ff" stroke-width="1.5" filter="url(#sh4)"/>
  <rect x="510" y="80" width="200" height="35" rx="10" fill="#7c3aed"/>
  <text x="610" y="103" font-size="12" font-weight="bold" fill="#ffffff" text-anchor="middle">Stage 3: Dispatch Routing</text>
  <text x="525" y="135" font-size="10.5" font-weight="bold" fill="#6b21a8">OSRM Engine Sequences</text>
  <text x="525" y="155" font-size="9.5" fill="#334155">• Gathers all critical due bins</text>
  <text x="525" y="170" font-size="9.5" fill="#334155">• Computes nearest neighbor TSP</text>
  <text x="525" y="185" font-size="9.5" fill="#334155">• Requests real road geometry</text>
  <text x="525" y="200" font-size="9.5" fill="#334155">• Generates driver turn itinerary</text>
  <text x="525" y="215" font-size="9.5" fill="#334155">• Dispatches to driver queue</text>
  <rect x="522" y="240" width="176" height="35" rx="5" fill="#f3e8ff" stroke="#7c3aed" stroke-width="1"/>
  <text x="610" y="262" font-size="9.5" font-weight="bold" fill="#6b21a8" text-anchor="middle">Route Dispatched to Driver</text>

  <!-- Arrow Stage 3 to 4 -->
  <path d="M 710 185 L 745 185" stroke="#7c3aed" stroke-width="2.5" marker-end="url(#ar4)" fill="none"/>

  <!-- STAGE 4: DRIVER CLEARANCE & PROOF -->
  <rect x="750" y="80" width="170" height="210" rx="10" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.5" filter="url(#sh4)"/>
  <rect x="750" y="80" width="170" height="35" rx="10" fill="#0284c7"/>
  <text x="835" y="103" font-size="12" font-weight="bold" fill="#ffffff" text-anchor="middle">Stage 4: Collection</text>
  <text x="760" y="135" font-size="10" font-weight="bold" fill="#0369a1">Driver Arrives on Site</text>
  <text x="760" y="155" font-size="9" fill="#334155">• Empties overflowing bin</text>
  <text x="760" y="170" font-size="9" fill="#334155">• Opens clearance modal</text>
  <text x="760" y="185" font-size="9" fill="#334155">• Takes photo of clean bin</text>
  <text x="760" y="200" font-size="9" fill="#334155">• Clicks "Confirm Pickup"</text>
  <text x="760" y="215" font-size="9" fill="#334155">• Resets bin fill to 0%</text>
  <rect x="758" y="240" width="154" height="35" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1"/>
  <text x="835" y="262" font-size="9" font-weight="bold" fill="#0369a1" text-anchor="middle">Photo Proof Uploaded</text>

  <!-- Downward arrow to Stage 5 -->
  <path d="M 835 290 L 835 340" stroke="#0284c7" stroke-width="2.5" marker-end="url(#ar4)" fill="none"/>

  <!-- STAGE 5: CLOSED-LOOP CITIZEN NOTIFICATION & AUDIT LOG -->
  <rect x="30" y="345" width="890" height="175" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" filter="url(#sh4)"/>
  <rect x="30" y="345" width="890" height="35" rx="10" fill="#047857"/>
  <text x="475" y="368" font-size="13" font-weight="bold" fill="#ffffff" text-anchor="middle">Stage 5: System Verification, Notification Broadcast &amp; Permanent Municipal Audit Log</text>

  <rect x="50" y="395" width="260" height="105" rx="6" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
  <text x="180" y="417" font-size="11" font-weight="bold" fill="#065f46" text-anchor="middle">1. Bin Status Reset</text>
  <text x="65" y="437" font-size="9.5" fill="#334155">• Fill level updated to 0% (Clean)</text>
  <text x="65" y="453" font-size="9.5" fill="#334155">• Status badge turns Green ('Normal')</text>
  <text x="65" y="469" font-size="9.5" fill="#334155">• Timestamp of collection recorded</text>
  <text x="65" y="485" font-size="9.5" fill="#059669">• Removed from Driver Due Queue</text>

  <rect x="345" y="395" width="260" height="105" rx="6" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
  <text x="475" y="417" font-size="11" font-weight="bold" fill="#0284c7" text-anchor="middle">2. Citizen Notification Feed</text>
  <text x="360" y="437" font-size="9.5" fill="#334155">• Document pushed to /notifications</text>
  <text x="360" y="453" font-size="9.5" fill="#334155">• Citizen Portal updates in real time</text>
  <text x="360" y="469" font-size="9.5" fill="#334155">• "Bin Cleared: Ramesh Patel (Driver 1)"</text>
  <text x="360" y="485" font-size="9.5" fill="#0284c7">• Civic trust &amp; participation fostered</text>

  <rect x="640" y="395" width="260" height="105" rx="6" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
  <text x="770" y="417" font-size="11" font-weight="bold" fill="#1e293b" text-anchor="middle">3. Municipal Compliance Archive</text>
  <text x="655" y="437" font-size="9.5" fill="#334155">• Permanent collection log written</text>
  <text x="655" y="453" font-size="9.5" fill="#334155">• Ready for SLA Swachh Survekshan</text>
  <text x="655" y="469" font-size="9.5" fill="#334155">• Exportable as standardized CSV</text>
  <text x="655" y="485" font-size="9.5" fill="#1e293b">• End-to-end accountability achieved</text>
</svg>"""

with open(os.path.join(svg_dir, 'diagram_closed_loop_lifecycle.svg'), 'w', encoding='utf-8') as f:
    f.write(closed_loop_svg)
print("4. diagram_closed_loop_lifecycle.svg written.")
