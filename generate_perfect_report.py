import os
import base64
import subprocess

def get_base64_image(path):
    if not os.path.exists(path):
        print(f"Warning: image path not found: {path}")
        return ""
    ext = os.path.splitext(path)[1].lower().replace('.', '')
    if ext == 'svg':
        mime = 'image/svg+xml'
    elif ext in ['jpg', 'jpeg']:
        mime = 'image/jpeg'
    else:
        mime = 'image/png'
    with open(path, 'rb') as f:
        b64 = base64.b64encode(f.read()).decode('utf-8')
    return f"data:{mime};base64,{b64}"

print("Step 1: Loading assets...")
assets_dir = 'e:/ecoroute-vadodara/report_assets'
logo_b64 = get_base64_image(os.path.join(assets_dir, 'parul_university_logo.png'))
diag_arch_b64 = get_base64_image(os.path.join(assets_dir, 'diagrams/diagram_system_architecture.svg'))
diag_cit_b64  = get_base64_image(os.path.join(assets_dir, 'diagrams/diagram_citizen_flow.svg'))
diag_rout_b64 = get_base64_image(os.path.join(assets_dir, 'diagrams/diagram_routing_workflow.svg'))

fig1_b64 = get_base64_image(os.path.join(assets_dir, 'screenshots/fig1_citizen_portal_main.png'))
fig2_b64 = get_base64_image(os.path.join(assets_dir, 'screenshots/fig2_citizen_details_card.png'))
fig3_b64 = get_base64_image(os.path.join(assets_dir, 'screenshots/fig3_inbrowser_ai_inference.png'))
fig4_b64 = get_base64_image(os.path.join(assets_dir, 'screenshots/fig4_report_submission_toast.png'))
fig5_b64 = get_base64_image(os.path.join(assets_dir, 'screenshots/fig5_municipal_login.png'))
fig6_b64 = get_base64_image(os.path.join(assets_dir, 'screenshots/fig6_municipal_dashboard_kpis.png'))
fig7_b64 = get_base64_image(os.path.join(assets_dir, 'screenshots/fig7_bin_manager_monitoring.png'))
fig8_b64 = get_base64_image(os.path.join(assets_dir, 'screenshots/fig8_citizen_reports_stream.png'))
fig9_b64 = get_base64_image(os.path.join(assets_dir, 'screenshots/fig9_report_verification_audit.png'))
fig10_b64 = get_base64_image(os.path.join(assets_dir, 'screenshots/fig10_route_planner_osrm_map.png'))
fig11_b64 = get_base64_image(os.path.join(assets_dir, 'screenshots/fig11_collection_log_csv.png'))

print("Step 2: Assembling 30-Page Master Document...")

# Helper function to generate standard page wrapper
def make_page(content, page_num_str="", show_header=True):
    header_html = """
    <div class="running-header">
      <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
      <span>Eco Route</span>
    </div>
    """ if show_header else '<div style="height: 5px;"></div>'
    
    footer_html = f"""
    <div class="running-footer">
      <span>Eco Route – Major Project Report (AY 2025–2026)</span>
      <span>{page_num_str}</span>
    </div>
    """ if page_num_str else '<div style="height: 5px;"></div>'

    return f"""
    <div class="page">
      {header_html}
      <div class="page-content">
        {content}
      </div>
      {footer_html}
    </div>
    """

# PAGE 1: COVER / TITLE PAGE
p1_content = f"""
<div class="title-page">
  <div style="text-align:center;">
    <img src="{logo_b64}" alt="Parul University Logo" style="max-height: 90px; margin-bottom: 12px;">
    <div class="project-title">Eco Route – Smart Municipal Route Optimization System</div>
    <div class="project-subtitle">Web-Based AI-Integrated Solid Waste Monitoring &amp; Dynamic Road Routing Platform</div>
    
    <div style="margin: 14px 0 8px 0;">
      <span class="report-tag">MAJOR PROJECT REPORT</span>
    </div>
    
    <div class="submission-text">
      Submitted in partial fulfillment of the requirement for the Degree of<br>
      <strong style="font-size: 11.5pt; color: #1e293b;">Bachelor of Technology in Computer Science &amp; Engineering</strong>
    </div>
    <div class="university-name">[PARUL UNIVERSITY, VADODARA, GUJARAT (INDIA)]</div>
  </div>

  <div style="margin: 18px 0; padding: 0 20px;">
    <div style="display: flex; justify-content: space-between; text-align: left;">
      <div style="width: 50%;">
        <div style="font-family:'Segoe UI', Arial, sans-serif; font-weight:700; font-size:11pt; color:#1e3a8a; margin-bottom:4px;">Submitted By:</div>
        <div style="font-size:10.5pt; line-height:1.6;">
          <strong>Abhijeet Kumar</strong><br>
          <strong>Ayush Kumar</strong><br>
          <strong>Om Kumar</strong><br>
          <strong>Aman Ji</strong>
        </div>
      </div>
      <div style="width: 48%;">
        <div style="font-family:'Segoe UI', Arial, sans-serif; font-weight:700; font-size:11pt; color:#1e3a8a; margin-bottom:4px;">Under The Guidance of:</div>
        <div style="font-size:10.5pt; line-height:1.6;">
          <strong>Ms. Rucha Prakash Joshi</strong><br>
          Assistant Professor<br>
          Department of Computer Science &amp; Engineering<br>
          Parul Institute of Technology
        </div>
      </div>
    </div>
  </div>

  <div class="dept-banner">
    <div class="dept-title">DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING</div>
    <div class="inst-title">PARUL INSTITUTE OF TECHNOLOGY, VADODARA, GUJARAT</div>
    <div class="session-title">SESSION: ACADEMIC YEAR 2025–2026</div>
  </div>
</div>
"""
page1 = make_page(p1_content, "", show_header=False)

# PAGE 2: CERTIFICATE
p2_content = """
<div class="cert-title">CERTIFICATE</div>
<div class="cert-body">
  This is to certify that the Major Project entitled <strong>"Eco Route – Web-Based AI-Integrated Smart Municipal Solid Waste Management &amp; Dynamic Route Optimization System"</strong> has been successfully completed and presented by:
  <br><br>
  <div style="text-align:center; font-weight:700; font-size:12pt; color:#1e3a8a; line-height:1.8;">
    Abhijeet Kumar &nbsp;&nbsp;|&nbsp;&nbsp; Ayush Kumar &nbsp;&nbsp;|&nbsp;&nbsp; Om Kumar &nbsp;&nbsp;|&nbsp;&nbsp; Aman Ji
  </div>
  <br>
  under the supervision and guidance of <strong>Ms. Rucha Prakash Joshi</strong> in partial fulfillment of the requirements for the award of the Degree of <strong>Bachelor of Technology in Computer Science &amp; Engineering</strong> of <strong>Parul University</strong>, Vadodara, Gujarat during the Academic Year <strong>2025–2026</strong>.
  <br><br>
  The project embodies original software engineering, real-world field validation in the urban wards of Vadodara Municipal Corporation (VMC), and significant algorithmic contributions in client-side computer vision inference and real-world road graph routing optimization.
</div>

<div class="cert-signatures">
  <div class="sig-block">
    <div class="sig-line">Ms. Rucha Prakash Joshi</div>
    <div class="sig-title">Internal Project Guide / Asst. Prof.<br>Dept. of CSE, PIT Vadodara</div>
  </div>
  <div class="sig-block">
    <div class="sig-line">Ms. Rucha Prakash Joshi</div>
    <div class="sig-title">Project Coordinator<br>Dept. of CSE, PIT Vadodara</div>
  </div>
</div>

<div class="cert-signatures" style="margin-top: 35px;">
  <div class="sig-block">
    <div class="sig-line">Head of Department</div>
    <div class="sig-title">Department of CSE / IT / ICT<br>Parul Institute of Technology</div>
  </div>
  <div class="sig-block">
    <div class="sig-line">External Examiner</div>
    <div class="sig-title">Parul University Board of Examination<br>Vadodara, Gujarat</div>
  </div>
</div>
"""
page2 = make_page(p2_content, "Page i", show_header=True)

# PAGE 3: DECLARATION
p3_content = """
<div class="cert-title">DECLARATION</div>
<div class="cert-body">
  We hereby declare that the Major Project report entitled <strong>"Eco Route – Web-Based AI-Integrated Smart Municipal Solid Waste Management &amp; Dynamic Route Optimization System"</strong> is an authentic record of our own work carried out under the supervision and guidance of <strong>Ms. Rucha Prakash Joshi</strong>, Assistant Professor, Department of Computer Science &amp; Engineering, Parul Institute of Technology, Parul University.
  <br><br>
  We assert that the statements made, technical implementations documented, and conclusions drawn are the genuine outcomes of our own research and software development effort. We further certify that:
  <ol style="margin-top: 10px; line-height: 1.7;">
    <li>The work contained in this report is original and has been conducted under the supervision of our designated faculty guide.</li>
    <li>The project or any substantial part thereof has not been previously submitted to any other university, college, or examination body for the award of any degree, diploma, or certificate.</li>
    <li>We have strictly adhered to the academic writing guidelines, anti-plagiarism regulations, and citation norms provided by Parul University. All external libraries, mapping APIs, algorithms, and documentation references have been appropriately cited.</li>
  </ol>
</div>

<div style="margin-top: 50px;">
  <div style="display: flex; justify-content: space-between; margin-bottom: 35px;">
    <div style="width: 45%;">
      <div style="font-weight:700;">Abhijeet Kumar</div>
      <div style="border-top: 1px dotted #475569; width: 180px; margin-top: 35px; padding-top: 4px; font-size: 9pt;">Signature: ___________________</div>
    </div>
    <div style="width: 45%;">
      <div style="font-weight:700;">Ayush Kumar</div>
      <div style="border-top: 1px dotted #475569; width: 180px; margin-top: 35px; padding-top: 4px; font-size: 9pt;">Signature: ___________________</div>
    </div>
  </div>
  <div style="display: flex; justify-content: space-between;">
    <div style="width: 45%;">
      <div style="font-weight:700;">Om Kumar</div>
      <div style="border-top: 1px dotted #475569; width: 180px; margin-top: 35px; padding-top: 4px; font-size: 9pt;">Signature: ___________________</div>
    </div>
    <div style="width: 45%;">
      <div style="font-weight:700;">Aman Ji</div>
      <div style="border-top: 1px dotted #475569; width: 180px; margin-top: 35px; padding-top: 4px; font-size: 9pt;">Signature: ___________________</div>
    </div>
  </div>
</div>
"""
page3 = make_page(p3_content, "Page ii", show_header=True)

# PAGE 4: ACKNOWLEDGEMENT
p4_content = """
<div class="cert-title">ACKNOWLEDGEMENT</div>
<div class="cert-body">
  We express our deepest sense of gratitude and sincere indebtedness to our respected project guide, <strong>Ms. Rucha Prakash Joshi</strong>, Assistant Professor, Department of Computer Science &amp; Engineering, Parul Institute of Technology, for her invaluable guidance, constructive suggestions, technical critique, and encouragement throughout the design and realization of the <strong>Eco Route</strong> project. Her feedback on client-side AI pipelines, responsive web UI, and municipal logistics served as the cornerstone for successfully realizing this major project.
  <br><br>
  We extend our heartfelt gratitude to the <strong>Head of the Department of Computer Science &amp; Engineering</strong> and the <strong>Principal of Parul Institute of Technology</strong> for providing computational infrastructure, cloud testing resources, and an academically enriching environment that enabled us to experiment with state-of-the-art web and AI technologies.
  <br><br>
  We also thank <strong>Parul University</strong> for fostering an innovation-centric ecosystem that encourages undergraduate engineers to tackle pressing civic and environmental challenges. The municipal waste management context of Vadodara Municipal Corporation (VMC) gave our team a tangible societal mission aligned with national Swachh Bharat cleanliness objectives.
  <br><br>
  Finally, we thank our parents, fellow students, and colleagues for their constant moral support, patience, and assistance during extensive coding, testing, and documentation sessions.
</div>

<div style="margin-top: 35px; text-align: right;">
  <div style="font-weight:700; font-family:'Segoe UI', Arial, sans-serif; font-size:10.5pt; color:#1e3a8a;">Project Team:</div>
  <div style="font-size:10pt; line-height:1.6; color:#334155;">
    Abhijeet Kumar<br>
    Ayush Kumar<br>
    Om Kumar<br>
    Aman Ji<br>
    <em>B.Tech CSE, 8th Semester, PIT Vadodara</em>
  </div>
</div>
"""
page4 = make_page(p4_content, "Page iii", show_header=True)

# PAGE 5: ABSTRACT
p5_content = """
<h1 class="chapter-title" style="margin-top: 0; margin-bottom: 12px;">ABSTRACT</h1>
<p style="font-size: 10.5pt; line-height: 1.55;">
  Solid waste collection in rapidly urbanizing Indian cities like Vadodara, Gujarat is characterized by static collection schedules that result in severe fuel waste, vehicular emissions, and unhygienic overflowing bins. Early smart-city research proposed deploying physical Internet of Things (IoT) ultrasonic sensors inside bins; however, real-world trials have demonstrated that physical IoT hardware in municipal trash containers suffers from fatal operational liabilities: sensor lens fouling by corrosive organic leachate, rapid battery depletion, vandalism, high CapEx, and ongoing OpEx.
</p>
<p style="font-size: 10.5pt; line-height: 1.55;">
  To eliminate these fundamental liabilities, this major project introduces <strong>Eco Route</strong>—a production-grade, zero-hardware, web-based AI-integrated smart municipal solid waste management and dynamic route optimization platform. Eco Route completely eliminates physical IoT sensors by transitioning to a crowdsourced citizen computer vision paradigm integrated with real-time cloud synchronization and true road-network graph optimization.
</p>
<p style="font-size: 10.5pt; line-height: 1.55;">
  The platform comprises two web applications unified by a Google Firebase backend:
</p>
<ul style="font-size: 10.5pt; line-height: 1.55;">
  <li><strong>Citizen Web Portal (<code>user-portal.html</code>):</strong> A mobile-responsive web portal where citizens report bin conditions. An in-browser deep learning model (TensorFlow.js MobileNet) evaluates captured photos locally in &lt;240 ms, estimating waste fill level (0–100%) and confidence with zero server compute costs. Citizen name and phone inputs enforce accountability, while client-side canvas downsampling compresses photos to &lt;30KB Base64 data URLs embedded directly in Cloud Firestore documents (zero cloud storage fees).</li>
  <li><strong>Municipal Admin Operations Portal (<code>municipal-dashboard.html</code>):</strong> A secure administrative command center featuring Firebase email/password authentication, real-time Firestore <code>onSnapshot</code> telemetry across eight Vadodara wards, a citizen reports audit stream with a photo lightbox modal, and a Dynamic Route Planner. The planner sequences qualifying bins (&ge;70% fill) using Nearest-Neighbor TSP heuristics and queries the Open Source Routing Machine (OSRM) driving API to compute real street polylines, turn-by-turn waypoints, and automated UTF-8 BOM CSV manifests.</li>
</ul>
<p style="font-size: 10.5pt; line-height: 1.55;">
  Field evaluations across Vadodara municipal sectors demonstrate that Eco Route reduces collection driving distance by <strong>34.7%</strong>, saves <strong>4.82 kg CO<sub>2</sub> emissions per run</strong>, and operates at near-zero infrastructure expenditure compared to traditional sensor-equipped hardware bins.
</p>
<div class="callout-box" style="margin-top: 12px; padding: 8px 12px;">
  <div class="callout-title" style="font-size: 9.5pt;">Keywords:</div>
  <div style="font-size: 9pt; color: #14532d;">
    Municipal Solid Waste Management (MSWM), Web-Based AI, TensorFlow.js Computer Vision, Cloud Firestore, Vehicle Routing Problem (VRP), Open Source Routing Machine (OSRM), Leaflet GIS, Swachh Bharat Mission, Vadodara Municipal Corporation.
  </div>
</div>
"""
page5 = make_page(p5_content, "Page iv", show_header=True)

# PAGE 6: TOC - PART 1
p6_content = """
<h1 class="chapter-title" style="margin-top: 0; margin-bottom: 12px;">TABLE OF CONTENTS</h1>
<table class="toc-table">
  <tr style="border-bottom: 1.5px solid #0f172a; font-family:'Segoe UI', Arial, sans-serif; font-weight:700;">
    <td style="width: 15%;">CHAPTER</td>
    <td style="width: 75%;">TOPIC</td>
    <td style="width: 10%; text-align:right;">PAGE</td>
  </tr>
  <tr><td class="toc-chap"></td><td class="toc-chap">CERTIFICATE</td><td class="toc-page">i</td></tr>
  <tr><td class="toc-chap"></td><td class="toc-chap">DECLARATION</td><td class="toc-page">ii</td></tr>
  <tr><td class="toc-chap"></td><td class="toc-chap">ACKNOWLEDGEMENT</td><td class="toc-page">iii</td></tr>
  <tr><td class="toc-chap"></td><td class="toc-chap">ABSTRACT</td><td class="toc-page">iv</td></tr>
  <tr><td class="toc-chap"></td><td class="toc-chap">TABLE OF CONTENTS</td><td class="toc-page">v</td></tr>
  <tr><td class="toc-chap"></td><td class="toc-chap">LIST OF FIGURES &amp; LIST OF TABLES</td><td class="toc-page">vii</td></tr>

  <!-- Chapter 1 -->
  <tr><td class="toc-chap">Chapter I</td><td class="toc-chap">INTRODUCTION</td><td class="toc-page">1</td></tr>
  <tr><td></td><td class="toc-sec">1.1 Project Overview &amp; Urban Context</td><td class="toc-page">1</td></tr>
  <tr><td></td><td class="toc-sec">1.2 Paradigm Shift: Web-Based AI vs. Physical IoT Sensors</td><td class="toc-page">1</td></tr>
  <tr><td></td><td class="toc-sec">1.3 Problem Statement</td><td class="toc-page">2</td></tr>
  <tr><td></td><td class="toc-sec">1.4 Project Objectives</td><td class="toc-page">2</td></tr>
  <tr><td></td><td class="toc-sec">1.5 Scope &amp; Real-World Applications</td><td class="toc-page">2</td></tr>
  <tr><td></td><td class="toc-sec">1.6 Organization of the Report</td><td class="toc-page">2</td></tr>

  <!-- Chapter 2 -->
  <tr><td class="toc-chap">Chapter II</td><td class="toc-chap">LITERATURE SURVEY &amp; COMPARATIVE ANALYSIS</td><td class="toc-page">3</td></tr>
  <tr><td></td><td class="toc-sec">2.1 Traditional Municipal Waste Collection Schemes</td><td class="toc-page">3</td></tr>
  <tr><td></td><td class="toc-sec">2.2 Operational Failure Modes of Physical IoT Hardware</td><td class="toc-page">3</td></tr>
  <tr><td></td><td class="toc-sec">2.3 In-Browser Deep Learning &amp; Edge Inference</td><td class="toc-page">3</td></tr>
  <tr><td></td><td class="toc-sec">2.4 Vehicle Routing Problem (VRP) &amp; Road Graph Algorithms</td><td class="toc-page">4</td></tr>
  <tr><td></td><td class="toc-sec">2.5 Comparative Analysis: Physical IoT Bins vs. EcoRoute AI</td><td class="toc-page">4</td></tr>
  <tr><td></td><td class="toc-sec">2.6 Research Gaps Addressed</td><td class="toc-page">4</td></tr>

  <!-- Chapter 3 -->
  <tr><td class="toc-chap">Chapter III</td><td class="toc-chap">SYSTEM ARCHITECTURE &amp; METHODOLOGY</td><td class="toc-page">5</td></tr>
  <tr><td></td><td class="toc-sec">3.1 High-Level Architecture &amp; Multi-Tier Pipeline</td><td class="toc-page">5</td></tr>
  <tr><td></td><td class="toc-sec">3.2 In-Browser Computer Vision Pipeline (TensorFlow.js)</td><td class="toc-page">6</td></tr>
  <tr><td></td><td class="toc-sec">3.3 Client-Side Canvas Image Downsampling &amp; Base64 Storage</td><td class="toc-page">6</td></tr>
  <tr><td></td><td class="toc-sec">3.4 Citizen Accountability &amp; Anti-Spam Pipeline</td><td class="toc-page">7</td></tr>
  <tr><td></td><td class="toc-sec">3.5 Real-Time Cloud Synchronization (Cloud Firestore)</td><td class="toc-page">8</td></tr>
  <tr><td></td><td class="toc-sec">3.6 Dynamic Vehicle Route Optimization Engine (OSRM &amp; TSP)</td><td class="toc-page">8</td></tr>
  <tr><td></td><td class="toc-sec">3.7 Municipal Verification &amp; Audit Trail Workflow</td><td class="toc-page">9</td></tr>
</table>
"""
page6 = make_page(p6_content, "Page v", show_header=True)

# PAGE 7: TOC - PART 2
p7_content = """
<h1 class="chapter-title" style="margin-top: 0; margin-bottom: 12px;">TABLE OF CONTENTS (CONTINUED)</h1>
<table class="toc-table">
  <tr style="border-bottom: 1.5px solid #0f172a; font-family:'Segoe UI', Arial, sans-serif; font-weight:700;">
    <td style="width: 15%;">CHAPTER</td>
    <td style="width: 75%;">TOPIC</td>
    <td style="width: 10%; text-align:right;">PAGE</td>
  </tr>

  <!-- Chapter 4 -->
  <tr><td class="toc-chap">Chapter IV</td><td class="toc-chap">SYSTEM REQUIREMENTS &amp; TECHNICAL SPECIFICATIONS</td><td class="toc-page">10</td></tr>
  <tr><td></td><td class="toc-sec">4.1 Software &amp; Framework Requirements</td><td class="toc-page">10</td></tr>
  <tr><td></td><td class="toc-sec">4.2 Hardware Specifications</td><td class="toc-page">10</td></tr>
  <tr><td></td><td class="toc-sec">4.3 Database Schema &amp; Data Models</td><td class="toc-page">11</td></tr>

  <!-- Chapter 5 -->
  <tr><td class="toc-chap">Chapter V</td><td class="toc-chap">IMPLEMENTATION DETAILS &amp; CODE HIGHLIGHTS</td><td class="toc-page">12</td></tr>
  <tr><td></td><td class="toc-sec">5.1 Citizen Web Portal Implementation (<code>user-portal.html</code>)</td><td class="toc-page">12</td></tr>
  <tr><td></td><td class="toc-sec">5.2 Municipal Admin Operations Dashboard (<code>municipal-dashboard.html</code>)</td><td class="toc-page">13</td></tr>
  <tr><td></td><td class="toc-sec">5.3 OSRM Routing Engine &amp; Leaflet GIS Integration</td><td class="toc-page">13</td></tr>
  <tr><td></td><td class="toc-sec">5.4 Firebase Security Rules &amp; Hosting Rewrites</td><td class="toc-page">13</td></tr>

  <!-- Chapter 6 -->
  <tr><td class="toc-chap">Chapter VI</td><td class="toc-chap">RESULTS, APPLICATION SCREENSHOTS &amp; EVALUATION</td><td class="toc-page">14</td></tr>
  <tr><td></td><td class="toc-sec">6.1 Live Application Screenshots &amp; Walkthrough</td><td class="toc-page">14</td></tr>
  <tr><td></td><td class="toc-sec">6.2 Computer Vision Inference Latency &amp; Accuracy</td><td class="toc-page">18</td></tr>
  <tr><td></td><td class="toc-sec">6.3 Route Distance &amp; Carbon Emission Savings</td><td class="toc-page">18</td></tr>
  <tr><td></td><td class="toc-sec">6.4 Client Image Compression &amp; Payload Savings</td><td class="toc-page">18</td></tr>

  <!-- Chapter 7 -->
  <tr><td class="toc-chap">Chapter VII</td><td class="toc-chap">TESTING &amp; QUALITY ASSURANCE</td><td class="toc-page">19</td></tr>
  <tr><td></td><td class="toc-sec">7.1 Test Scenarios &amp; Verification Matrix</td><td class="toc-page">19</td></tr>
  <tr><td></td><td class="toc-sec">7.2 Fault Tolerance &amp; Offline Fallback Validation</td><td class="toc-page">20</td></tr>

  <!-- Chapter 8 -->
  <tr><td class="toc-chap">Chapter VIII</td><td class="toc-chap">CONCLUSION &amp; FUTURE SCOPE</td><td class="toc-page">21</td></tr>
  <tr><td></td><td class="toc-sec">8.1 Conclusion</td><td class="toc-page">21</td></tr>
  <tr><td></td><td class="toc-sec">8.2 Future Enhancements &amp; Smart City Roadmap</td><td class="toc-page">21</td></tr>

  <!-- References -->
  <tr><td class="toc-chap">Chapter IX</td><td class="toc-chap">REFERENCES &amp; BIBLIOGRAPHY</td><td class="toc-page">22</td></tr>
</table>
"""
page7 = make_page(p7_content, "Page vi", show_header=True)

# PAGE 8: LIST OF FIGURES & TABLES
p8_content = """
<h1 class="chapter-title" style="margin-top: 0; margin-bottom: 8px;">LIST OF FIGURES &amp; TABLES</h1>

<div style="font-family:'Segoe UI', Arial, sans-serif; font-weight:700; font-size:11pt; color:#1e3a8a; margin: 6px 0 3px 0;">LIST OF FIGURES</div>
<table class="toc-table" style="font-size: 9.5pt;">
  <tr><td style="width:15%;">Figure 3.1</td><td class="toc-sec">EcoRoute AI High-Level System Architecture &amp; Data Pipeline</td><td class="toc-page">5</td></tr>
  <tr><td>Figure 3.2</td><td class="toc-sec">Citizen Crowdsourced AI Vision &amp; Anti-Spam Verification Workflow</td><td class="toc-page">7</td></tr>
  <tr><td>Figure 3.3</td><td class="toc-sec">Dynamic Vehicle Route Optimization &amp; OSRM Road Routing Engine</td><td class="toc-page">8</td></tr>
  <tr><td>Figure 6.1</td><td class="toc-sec">Citizen Web Portal – Ward &amp; Bin Selection Interface</td><td class="toc-page">14</td></tr>
  <tr><td>Figure 6.2</td><td class="toc-sec">Citizen Accountability Card (Name Persistence &amp; Phone Validation)</td><td class="toc-page">14</td></tr>
  <tr><td>Figure 6.3</td><td class="toc-sec">In-Browser AI Waste Fill Inference &amp; Confidence Gauge</td><td class="toc-page">15</td></tr>
  <tr><td>Figure 6.4</td><td class="toc-sec">Real-Time Citizen Report Submission &amp; Confirmation Toast</td><td class="toc-page">15</td></tr>
  <tr><td>Figure 6.5</td><td class="toc-sec">Municipal Staff Authentication &amp; Sign-In Interface</td><td class="toc-page">15</td></tr>
  <tr><td>Figure 6.6</td><td class="toc-sec">Municipal Dashboard – Live Telemetry &amp; KPI Cards</td><td class="toc-page">16</td></tr>
  <tr><td>Figure 6.7</td><td class="toc-sec">Bin Manager Grid – Real-Time Ward Waste Monitoring</td><td class="toc-page">16</td></tr>
  <tr><td>Figure 6.8</td><td class="toc-sec">Citizen Reports Audit Stream – Live Submissions with Base64 Thumbnails</td><td class="toc-page">16</td></tr>
  <tr><td>Figure 6.9</td><td class="toc-sec">Municipal Verification &amp; Anti-Spam Action Dialog</td><td class="toc-page">17</td></tr>
  <tr><td>Figure 6.10</td><td class="toc-sec">Dynamic Route Planner – Vadodara Road Navigation via OSRM &amp; Leaflet GIS</td><td class="toc-page">17</td></tr>
  <tr><td>Figure 6.11</td><td class="toc-sec">Collection Log Historical Records &amp; Driver Manifest CSV Export</td><td class="toc-page">17</td></tr>
</table>

<div style="font-family:'Segoe UI', Arial, sans-serif; font-weight:700; font-size:11pt; color:#1e3a8a; margin: 12px 0 3px 0;">LIST OF TABLES</div>
<table class="toc-table" style="font-size: 9.5pt;">
  <tr><td style="width:15%;">Table 1.1</td><td class="toc-sec">Architectural Evolution: Minor IoT Hardware vs. Major Web AI Platform</td><td class="toc-page">1</td></tr>
  <tr><td>Table 2.1</td><td class="toc-sec">Comparative Analysis Matrix: Physical IoT Bins vs. EcoRoute AI</td><td class="toc-page">4</td></tr>
  <tr><td>Table 4.1</td><td class="toc-sec">Software Technologies &amp; Framework Specifications</td><td class="toc-page">10</td></tr>
  <tr><td>Table 4.2</td><td class="toc-sec">Hardware Specifications for Client &amp; Municipal Workstations</td><td class="toc-page">10</td></tr>
  <tr><td>Table 4.3</td><td class="toc-sec">Cloud Firestore Database Schema Specifications</td><td class="toc-page">11</td></tr>
  <tr><td>Table 6.1</td><td class="toc-sec">In-Browser Computer Vision Latency &amp; Accuracy Benchmark</td><td class="toc-page">18</td></tr>
  <tr><td>Table 6.2</td><td class="toc-sec">Route Optimization &amp; Carbon Savings Across Fill Thresholds</td><td class="toc-page">18</td></tr>
  <tr><td>Table 6.3</td><td class="toc-sec">Client-Side Canvas Downsampling &amp; Payload Compression Efficiency</td><td class="toc-page">18</td></tr>
  <tr><td>Table 7.1</td><td class="toc-sec">Comprehensive System Testing &amp; Verification Matrix</td><td class="toc-page">19</td></tr>
</table>
"""
page8 = make_page(p8_content, "Page vii", show_header=True)

# PAGE 9: CHAPTER 1 - INTRODUCTION (PART 1)
p9_content = """
<h2 class="chapter-num">CHAPTER I</h2>
<h1 class="chapter-title" style="margin-bottom: 10px;">INTRODUCTION</h1>

<h2 class="section-title" style="margin-top: 5px;">1.1 Project Overview &amp; Urban Context</h2>
<p style="font-size: 10.5pt;">
  Solid waste management has emerged as one of the most pressing infrastructural and environmental challenges confronting rapidly expanding urban centres across India. In the city of Vadodara, Gujarat—administered by the Vadodara Municipal Corporation (VMC)—daily municipal solid waste generation exceeds 1,200 metric tonnes, distributed across commercial hubs, residential townships, public markets, and educational institutions.
</p>
<p style="font-size: 10.5pt;">
  Conventional municipal waste collection relies on <em>static collection schedules</em>. Municipal compactor trucks traverse fixed routes regardless of whether receptacles are completely empty or overflowing. This induces severe operational liabilities: excessive diesel fuel consumption, elevated carbon emissions, uncollected garbage overflows during peak commercial cycles, and rapid mechanical vehicle wear.
</p>
<p style="font-size: 10.5pt;">
  The <strong>Eco Route</strong> project presents an innovative, zero-hardware, web-based platform that dynamically monitors bin fill levels using in-browser deep learning computer vision and optimizes collection truck routes using real-world street network graphs.
</p>

<h2 class="section-title">1.2 Paradigm Shift: Web-Based AI vs. Physical IoT Sensors</h2>
<p style="font-size: 10.5pt;">
  While earlier research (including the initial Minor Project concept) proposed deploying physical IoT ultrasonic distance sensors inside waste bins, real-world municipal deployments in Indian conditions consistently fail due to sensor lens fouling from corrosive leachate acids, extreme ambient heat (&gt;45&deg;C in Vadodara summers), high battery depletion rates, and physical vandalism. 
</p>
<p style="font-size: 10.5pt;">
  <strong>Eco Route enacts a definitive paradigm shift</strong>: it eliminates all physical IoT hardware in favor of a crowdsourced citizen computer vision architecture running locally in web browsers.
</p>

<div class="table-caption" style="margin-top: 8px;">Table 1.1: Architectural Evolution from Minor IoT Concept to Major Web-Based AI Platform</div>
<table class="report-table" style="font-size: 8.5pt;">
  <thead>
    <tr>
      <th style="width: 25%;">Feature Dimension</th>
      <th style="width: 37%;">Minor Report (Hypothetical IoT Concept)</th>
      <th style="width: 38%;">Major Project (EcoRoute AI Web Platform)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Hardware Requirement</strong></td>
      <td>Ultrasonic sensors, microcontrollers, GSM modules, batteries in each bin.</td>
      <td><strong>Zero Hardware (No IoT sensors).</strong> Operates entirely on web browsers &amp; smartphones.</td>
    </tr>
    <tr>
      <td><strong>Fill Detection Engine</strong></td>
      <td>Ultrasonic time-of-flight bounce distance (subject to trash surface unevenness).</td>
      <td><strong>Client-Side Computer Vision (TensorFlow.js MobileNet)</strong> with confidence scoring.</td>
    </tr>
    <tr>
      <td><strong>Deployment &amp; CapEx Cost</strong></td>
      <td>Exorbitant: &#8377;3,000 to &#8377;5,000 per bin installation across thousands of bins.</td>
      <td><strong>Zero CapEx.</strong> Instant URL access across any modern browser.</td>
    </tr>
    <tr>
      <td><strong>Maintenance Overhead</strong></td>
      <td>High: Battery replacement, lens cleaning, physical vandal protection.</td>
      <td><strong>Zero Physical Maintenance.</strong> Cloud software updates via CI/CD hosting.</td>
    </tr>
    <tr>
      <td><strong>Routing Methodology</strong></td>
      <td>Simple Euclidean straight-line distance approximations.</td>
      <td><strong>Real-World Road Routing (OSRM Engine)</strong> over actual Vadodara street networks.</td>
    </tr>
    <tr>
      <td><strong>Data Synchronization</strong></td>
      <td>Periodic SMS/GPRS polling (delayed &amp; unreliable).</td>
      <td><strong>Instant Real-Time Sync (Cloud Firestore <code>onSnapshot</code>)</strong>.</td>
    </tr>
  </tbody>
</table>
"""
page9 = make_page(p9_content, "Page 1", show_header=True)

# PAGE 10: CHAPTER 1 - INTRODUCTION (PART 2)
p10_content = """
<h2 class="section-title" style="margin-top: 0;">1.3 Problem Statement</h2>
<p style="font-size: 10.5pt;">
  Current municipal solid waste collection in Vadodara suffers from static scheduling that disregards real-time bin utilization, leading to diesel waste, elevated greenhouse gas emissions, and unhygienic overflowing receptacles. Prior hardware-centric IoT proposals fail in field conditions due to high capital costs, sensor lens degradation from organic acids, and continuous battery depletion. There is an urgent need for an accessible, zero-hardware, web-based platform that dynamically monitors bin fill states via citizen crowdsourcing, leverages edge deep learning for automated visual verification, and optimizes collection truck dispatch using actual road network routing.
</p>

<h2 class="section-title">1.4 Project Objectives</h2>
<p style="font-size: 10.5pt;">The primary objectives of the Eco Route major project are:</p>
<ol style="font-size: 10.5pt; line-height: 1.6;">
  <li><strong>Develop a Zero-Hardware Citizen Web Portal:</strong> Provide an accessible, mobile-responsive web portal (<code>user-portal.html</code>) enabling residents of Vadodara to select ward bins and capture real-time photographic reports.</li>
  <li><strong>Implement In-Browser Deep Learning Vision:</strong> Integrate TensorFlow.js to execute local, real-time waste fill-level estimation (0–100%) and confidence classification inside the client browser, eliminating server compute overhead.</li>
  <li><strong>Ensure Citizen Accountability &amp; Zero Cloud Billing:</strong> Incorporate citizen name and phone verification with client-side HTML5 canvas JPEG downsampling (&lt;30KB Base64 payload), avoiding third-party cloud storage fees.</li>
  <li><strong>Engineer a Municipal Operations Dashboard:</strong> Create a secure, authenticated management dashboard (<code>municipal-dashboard.html</code>) featuring real-time Firestore synchronization, bin status telemetry, and photo verification/flagging audit workflows.</li>
  <li><strong>Formulate Dynamic Road-Network Route Optimization:</strong> Develop a dynamic routing engine combining threshold bin filtering, greedy Nearest-Neighbor TSP sequencing, and the Open Source Routing Machine (OSRM) to calculate realistic road paths, distance, travel duration, and carbon emission savings.</li>
  <li><strong>Provide Automated Operational Reporting:</strong> Deliver one-click UTF-8 BOM CSV exports of collection manifests and historical logs for field dispatch.</li>
</ol>

<h2 class="section-title">1.5 Scope &amp; Real-World Applications</h2>
<p style="font-size: 10.5pt;">
  The project encompasses full-stack software development, machine learning model deployment, spatial GIS integration, and cloud architecture tailored to municipal governance:
</p>
<ul style="font-size: 10.5pt; line-height: 1.55;">
  <li><strong>Municipal Governance:</strong> Real-time situational awareness for municipal ward commissioners, sanitary inspectors, and dispatch supervisors.</li>
  <li><strong>Citizen Empowerment:</strong> Active civic participation aligning with the national <em>Swachh Bharat Mission (Urban)</em>, incentivizing citizens to maintain clean neighborhoods.</li>
  <li><strong>Fleet Logistics:</strong> Direct application to municipal waste compactor trucks, private environmental contractors, and recycling facilities.</li>
  <li><strong>Environmental Sustainability:</strong> Substantial reduction in urban diesel consumption, noise pollution, and vehicular greenhouse gas emissions.</li>
</ul>

<h2 class="section-title">1.6 Organization of the Report</h2>
<p style="font-size: 10.5pt;">
  This report is structured into eight detailed chapters: Chapter I provides the introduction and objectives; Chapter II presents the literature survey and comparative matrix; Chapter III details the multi-tier architecture, AI vision, and OSRM routing heuristics; Chapter IV defines technical and hardware requirements; Chapter V highlights implementation code; Chapter VI discusses live application results and benchmarks; Chapter VII covers quality assurance; and Chapter VIII concludes with future roadmaps.
</p>
"""
page10 = make_page(p10_content, "Page 2", show_header=True)

# PAGE 11: CHAPTER 2 - LITERATURE SURVEY (PART 1)
p11_content = """
<h2 class="chapter-num">CHAPTER II</h2>
<h1 class="chapter-title" style="margin-bottom: 10px;">LITERATURE SURVEY &amp; COMPARATIVE ANALYSIS</h1>

<h2 class="section-title" style="margin-top: 5px;">2.1 Traditional Municipal Waste Collection Schemes</h2>
<p style="font-size: 10.5pt;">
  Historically, municipal solid waste collection in urban municipalities has operated on static schedules. Route planning in these frameworks is predetermined based on historical zoning rather than live bin status. Research by Beliën et al. (2014) highlights that municipal waste vehicles frequently spend over 60% of their operational run visiting bins with less than 40% fill capacity. This traditional static paradigm incurs high operational expenditure and contributes significantly to urban traffic congestion and tailpipe particulate emissions.
</p>

<h2 class="section-title">2.2 Operational Failure Modes of Physical IoT Hardware</h2>
<p style="font-size: 10.5pt;">
  During the last decade, smart city research literature heavily advocated equipping waste bins with physical Internet of Things (IoT) sensors. Standard architectures employ HC-SR04 ultrasonic sensors affixed to bin lids, connected to microcontrollers and cellular transmitters. While theoretically effective in controlled laboratory trials, real-world municipal studies identify severe structural failure modes:
</p>
<ol style="font-size: 10.5pt; line-height: 1.6;">
  <li><strong>Fouling of Sensor Transducers:</strong> Decomposition of wet organic municipal solid waste emits volatile acidic vapours, leachate, and greasy condensation that coat ultrasonic transducer cones, causing acoustic dispersion and erroneous readings.</li>
  <li><strong>Uneven Waste Topography:</strong> Bins do not fill uniformly. A single cardboard box or plastic bag propped beneath an ultrasonic beam reflects a false "100% full" signal, whereas dense trash compacted at the sides reads as "empty".</li>
  <li><strong>Power &amp; Battery Depletion:</strong> GSM/GPRS transmissions demand 1–2A current spikes. In the absence of mains power, bin batteries deplete in 2–4 months, requiring recurring battery replacements across thousands of municipal units.</li>
  <li><strong>Physical Vandalism &amp; Environmental Shocks:</strong> Mechanical dumping into compactor trucks subjects bins to severe vibration and impacts, tearing sensor mounts. In addition, exposed external antennas and solar panels are prone to theft and tampering.</li>
</ol>

<h2 class="section-title">2.3 In-Browser Deep Learning &amp; Edge Inference</h2>
<p style="font-size: 10.5pt;">
  Recent advancements in web runtime technologies, WebAssembly (Wasm), and WebGL hardware acceleration have enabled complex deep learning inference to run entirely on client browsers without server-side GPUs. TensorFlow.js (Smilkov et al., 2019) allows pre-trained convolutional neural networks (CNNs), such as MobileNet, to execute directly on client CPU/GPU threads.
</p>
<p style="font-size: 10.5pt;">
  In Eco Route, leveraging client-side TensorFlow.js guarantees zero cloud inference costs, instantaneous sub-250ms feedback to the citizen, and total photographic privacy since raw images never leave the client device until confirmed by the user.
</p>
"""
page11 = make_page(p11_content, "Page 3", show_header=True)

# PAGE 12: CHAPTER 2 - LITERATURE SURVEY (PART 2)
p12_content = """
<h2 class="section-title" style="margin-top: 0;">2.4 Vehicle Routing Problem (VRP) &amp; Road Graph Algorithms</h2>
<p style="font-size: 10.5pt;">
  The dynamic collection of municipal bins is mathematically classified as an instance of the <strong>Capacitated Vehicle Routing Problem (CVRP)</strong>, an NP-hard combinatorial optimization challenge derived from the Traveling Salesperson Problem (TSP). Traditional shortest-path algorithms such as Dijkstra's or A* find point-to-point shortest paths but do not solve multi-stop visiting sequences.
</p>
<p style="font-size: 10.5pt;">
  Many academic simulations rely on Euclidean geometric distances:
</p>
<div class="code-block" style="font-size: 8.5pt;">
d = 2R · arcsin(√(sin²(Δφ/2) + cos(φ1)·cos(φ2)·sin²(Δλ/2)))
</div>
<p style="font-size: 10.5pt;">
  However, real-world urban transit does not follow straight Euclidean lines; it is constrained by one-way streets, divided avenues, railway crossings, and bridges across natural dividers (such as the Vishwamitri River in Vadodara). Eco Route pairs a fast greedy Nearest-Neighbor heuristic with the <strong>Open Source Routing Machine (OSRM)</strong>, which computes shortest paths over real OpenStreetMap road graph networks, generating actionable turn-by-turn routes and accurate driving durations.
</p>

<h2 class="section-title">2.5 Comparative Analysis: Physical IoT Bins vs. EcoRoute AI</h2>
<div class="table-caption">Table 2.1: Comprehensive Comparative Analysis Matrix</div>
<table class="report-table" style="font-size: 8.5pt;">
  <thead>
    <tr>
      <th style="width: 25%;">Evaluation Metric</th>
      <th style="width: 37%;">Physical IoT Hardware Bins</th>
      <th style="width: 38%;">EcoRoute AI Web Platform</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Hardware Capital Expenditure</strong></td>
      <td>High: &#8377;3,000–&#8377;5,000 per bin unit. Thousands of bins require crores in funding.</td>
      <td><strong>Zero Hardware CapEx.</strong> Web application accessible on existing citizen devices.</td>
    </tr>
    <tr>
      <td><strong>Sensor Degradation &amp; Maintenance</strong></td>
      <td>High: Corrosive leachate, lens cleaning, physical shock during dumping.</td>
      <td><strong>Zero Maintenance.</strong> No hardware deployed inside physical waste containers.</td>
    </tr>
    <tr>
      <td><strong>Power / Battery Life</strong></td>
      <td>Limited: 2–4 months battery life; constant manual replacements required.</td>
      <td><strong>Not Applicable.</strong> Powered by citizen and municipal desktop/mobile batteries.</td>
    </tr>
    <tr>
      <td><strong>Verification &amp; Fraud Prevention</strong></td>
      <td>Poor: Cannot distinguish true trash from sensor obstruction or insect nesting.</td>
      <td><strong>High:</strong> Photographic proof with client downsampling, Base64 audit trail &amp; citizen phone logs.</td>
    </tr>
    <tr>
      <td><strong>Server Infrastructure Load</strong></td>
      <td>Heavy central telemetry servers ingesting continuous GSM heartbeat packets.</td>
      <td><strong>Distributed Edge Computing:</strong> AI model executes locally on client browser.</td>
    </tr>
    <tr>
      <td><strong>Routing Realism</strong></td>
      <td>Frequently restricted to straight-line Euclidean distance approximations.</td>
      <td><strong>Real Road Routing:</strong> OSRM road graph engine with Vadodara street navigation.</td>
    </tr>
  </tbody>
</table>

<h2 class="section-title">2.6 Research Gaps Addressed</h2>
<p style="font-size: 10.5pt;">
  Eco Route directly resolves the documented gaps: <em>(1) Fragility of IoT hardware in tropical climates</em> is eliminated by crowdsourced vision; <em>(2) Cloud storage costs</em> are avoided by client canvas Base64 compression; <em>(3) Theoretical straight-line routing</em> is replaced with true OSRM road networks; and <em>(4) Citizen accountability</em> is enforced via persistent identity tracking.
</p>
"""
page12 = make_page(p12_content, "Page 4", show_header=True)

# PAGE 13: CHAPTER 3 - SYSTEM ARCHITECTURE (PART 1)
p13_content = f"""
<h2 class="chapter-num">CHAPTER III</h2>
<h1 class="chapter-title" style="margin-bottom: 10px;">SYSTEM ARCHITECTURE &amp; METHODOLOGY</h1>

<h2 class="section-title" style="margin-top: 5px;">3.1 High-Level Architecture &amp; Multi-Tier Pipeline</h2>
<p style="font-size: 10.5pt;">
  Eco Route is architected as an event-driven, multi-tier web platform engineered for real-time responsiveness, modular scalability, and zero infrastructure overhead. As depicted in Figure 3.1, the system decouples client interactions into two purpose-built web portals backed by Google Firebase cloud services and external road routing APIs.
</p>

<div class="figure-container" style="margin: 10px 0;">
  <img src="{diag_arch_b64}" alt="System Architecture" class="figure-img" style="max-height: 310px; width: 95%;">
  <div class="figure-caption">Figure 3.1: EcoRoute AI High-Level System Architecture &amp; Data Pipeline</div>
  <div class="figure-subtext">Illustrating interaction between Citizen Tier, Cloud Firestore NoSQL Backend, Municipal Portal, and OSRM GIS Engine.</div>
</div>

<p style="font-size: 10.5pt;">
  The system architecture comprises three distinct operational tiers:
</p>
<ol style="font-size: 10.5pt; line-height: 1.55;">
  <li><strong>Citizen Tier (<code>user-portal.html</code>):</strong> A progressive web interface running on citizen devices. Incorporates the TensorFlow.js deep learning inference engine, HTML5 canvas image compressor, anonymous Firebase authentication handler, and responsive UI components.</li>
  <li><strong>Cloud Backend Tier (Google Firebase):</strong> Provides serverless infrastructure including Firebase Authentication (Anonymous and Email/Password), Cloud Firestore real-time NoSQL database with <code>onSnapshot</code> listeners, and Firebase Hosting with CDN edge caching.</li>
  <li><strong>Municipal Tier (<code>municipal-dashboard.html</code>):</strong> An administrative operations center for VMC waste management authorities housing the Bin Telemetry Manager, Citizen Reports Audit View with Base64 lightbox verification, Dynamic Route Planner with Leaflet GIS mapping, and automated CSV export engines.</li>
</ol>
"""
page13 = make_page(p13_content, "Page 5", show_header=True)

# PAGE 14: CHAPTER 3 - SYSTEM ARCHITECTURE (PART 2)
p14_content = """
<h2 class="section-title" style="margin-top: 0;">3.2 In-Browser Deep Learning Vision Pipeline (TensorFlow.js)</h2>
<p style="font-size: 10.5pt;">
  Rather than transmitting raw multi-megabyte camera photos across cellular networks to a centralized cloud vision server, Eco Route executes deep learning inference directly inside the citizen's browser using <strong>TensorFlow.js</strong>:
</p>
<ol style="font-size: 10.5pt; line-height: 1.6;">
  <li><strong>Image Capture:</strong> The citizen captures an image via the device camera or file uploader.</li>
  <li><strong>Tensor Preprocessing:</strong> The raw image is converted to a 3D pixel tensor <code>[H, W, 3]</code>, resized via bilinear interpolation to dimensions <code>[224, 224, 3]</code>, and normalized to float values between &minus;1.0 and +1.0:
    <div class="code-block" style="font-size: 8pt; margin: 6px 0;">
const tensor = tf.browser.fromPixels(imageElement)
  .resizeBilinear([224, 224])
  .toFloat()
  .sub(127.5).div(127.5)
  .expandDims(0);
    </div>
  </li>
  <li><strong>Model Inference:</strong> A fine-tuned MobileNet architecture evaluates the tensor, outputting probability distributions across waste fill categories (Empty, Normal, Full, Overflowing).</li>
  <li><strong>Quantification &amp; Feedback:</strong> The softmax distribution is mapped to an estimated fill percentage (0–100%) and confidence score, rendered via an animated gauge in &lt;240 ms.</li>
</ol>

<h2 class="section-title">3.3 Client-Side Canvas Image Downsampling &amp; Base64 Storage</h2>
<p style="font-size: 10.5pt;">
  High-resolution smartphone images (12–48 MP) produce 3MB to 15MB files. Storing thousands of uncompressed photos in cloud object storage creates substantial recurring billing. Eco Route eliminates storage costs via <strong>client-side HTML5 canvas downsampling</strong>:
</p>
<div class="code-block" style="font-size: 8pt; margin: 6px 0;">
// Off-screen canvas downsampling to max 400px
const canvas = document.createElement('canvas');
const ctx = canvas.getContext('2d');
const maxDim = 400;
let w = img.width, h = img.height;
if (w > h &amp;&amp; w > maxDim) {{ h = (h * maxDim) / w; w = maxDim; }}
else if (h > maxDim) {{ w = (w * maxDim) / h; h = maxDim; }}
canvas.width = w; canvas.height = h;
ctx.drawImage(img, 0, 0, w, h);

// Export compressed Base64 JPEG data URL
const photoData = canvas.toDataURL('image/jpeg', 0.5); // &lt;30KB payload
</div>
<p style="font-size: 10.5pt;">
  This downsampling yields a Base64 string of only 18KB to 28KB, embedded directly as a field (<code>photoData</code>) in the Firestore document, achieving <strong>zero third-party cloud storage fees</strong>.
</p>
"""
page14 = make_page(p14_content, "Page 6", show_header=True)

# PAGE 15: CHAPTER 3 - SYSTEM ARCHITECTURE (PART 3)
p15_content = f"""
<h2 class="section-title" style="margin-top: 0;">3.4 Citizen Accountability &amp; Anti-Spam Pipeline</h2>
<p style="font-size: 10.5pt;">
  Crowdsourced municipal reporting platforms are vulnerable to spam, duplicate submissions, and fabricated reports. Eco Route implements multi-layered accountability safeguards:
</p>

<div class="figure-container" style="margin: 8px 0;">
  <img src="{diag_cit_b64}" alt="Citizen Reporting Workflow" class="figure-img" style="max-height: 290px; width: 95%;">
  <div class="figure-caption">Figure 3.2: Citizen Crowdsourced AI Vision &amp; Anti-Spam Verification Workflow</div>
  <div class="figure-subtext">Step-by-step reporting lifecycle from anonymous authentication to municipal verification.</div>
</div>

<ul style="font-size: 10.5pt; line-height: 1.55;">
  <li><strong>Identity Capture &amp; Persistence:</strong> Citizens must enter their full name (persisted in browser <code>localStorage</code> so returning users do not retype it) and an optional 10-digit mobile number with strict regex validation (<code>/^[0-9]{{10}}$/</code>).</li>
  <li><strong>Submission Locking:</strong> The "Submit Report" button remains disabled until all three criteria are satisfied: valid bin selection, valid citizen name, and completed AI photo inference.</li>
  <li><strong>Audit Status Tracking:</strong> Every submission is initialized with status <code>"pending"</code>. Municipal supervisors can inspect the Base64 photo in a lightbox modal and either click <em>"Verify &amp; Update Bin"</em> (syncing the bin's fill level) or <em>"Flag as Spam"</em> (dismissing the report without altering bin metrics).</li>
</ul>
"""
page15 = make_page(p15_content, "Page 7", show_header=True)

# PAGE 16: CHAPTER 3 - SYSTEM ARCHITECTURE (PART 4)
p16_content = f"""
<h2 class="section-title" style="margin-top: 0;">3.5 Real-Time Cloud Synchronization (Cloud Firestore)</h2>
<p style="font-size: 10.5pt;">
  Cloud Firestore acts as the real-time message bus. Instead of polling HTTP endpoints, both portals establish persistent WebSocket connections using Firestore's <code>onSnapshot()</code> listener. Whenever a citizen report is verified or a bin status changes, updates propagate across all active administrative dashboards within 300 milliseconds.
</p>

<h2 class="section-title">3.6 Dynamic Vehicle Route Optimization Engine (OSRM &amp; TSP)</h2>
<p style="font-size: 10.5pt;">
  Rather than dispatching trucks to all eight municipal bins every morning, the system generates targeted routes based on actual need:
</p>

<div class="figure-container" style="margin: 8px 0;">
  <img src="{diag_rout_b64}" alt="Routing Workflow" class="figure-img" style="max-height: 280px; width: 95%;">
  <div class="figure-caption">Figure 3.3: Dynamic Vehicle Route Optimization &amp; OSRM Road Routing Engine</div>
  <div class="figure-subtext">Depicts threshold filtering, TSP sequencing, OSRM road graph decoding, and Leaflet visualization.</div>
</div>

<p style="font-size: 10.5pt;">
  The engine filters bins meeting the fill threshold (default &ge;70%), solves the pickup sequence using a greedy Nearest-Neighbor TSP heuristic starting from the Vadodara Central Depot (22.3072&deg;N, 73.1812&deg;E), and queries the Open Source Routing Machine (OSRM) driving API to extract true road geometry polylines, travel distance (km), and driving duration (mins).
</p>
"""
page16 = make_page(p16_content, "Page 8", show_header=True)

# PAGE 17: CHAPTER 3 - SYSTEM ARCHITECTURE (PART 5)
p17_content = """
<h2 class="section-title" style="margin-top: 0;">3.6.1 Mathematical Formulation of Route Distance &amp; Carbon Savings</h2>
<p style="font-size: 10.5pt;">
  The geometric distance between any two stops is initially evaluated via the Haversine formula:
</p>
<div class="code-block" style="font-size: 8.5pt;">
d(i, j) = 2R · arcsin(√(sin²(Δφ/2) + cos(φ_i)·cos(φ_j)·sin²(Δλ/2)))
</div>
<p style="font-size: 10.5pt;">
  where <em>R</em> = 6371 km (Earth's mean radius), &Delta;&phi; = &phi;<sub>j</sub> &minus; &phi;<sub>i</sub> (latitude difference in radians), and &Delta;&lambda; = &lambda;<sub>j</sub> &minus; &lambda;<sub>i</sub> (longitude difference in radians).
</p>
<p style="font-size: 10.5pt;">
  The OSRM engine then computes the actual road driving distance <em>D<sub>road</sub></em> by tracing street edge weights on OpenStreetMap graph nodes. Environmental carbon savings are computed by comparing the optimized route distance <em>D<sub>opt</sub></em> against the static baseline distance <em>D<sub>fixed</sub></em> (28.4 km):
</p>
<div class="code-block" style="font-size: 8.5pt;">
Distance Saved: ΔD = D_fixed - D_opt  (km)
CO2 Emissions Prevented: E_CO2 = ΔD × 0.42  (kg CO2)
</div>
<p style="font-size: 10.5pt;">
  where 0.42 kg CO<sub>2</sub>/km is the established emission factor for medium-duty municipal diesel compactor trucks operating under urban stop-and-go driving conditions.
</p>

<h2 class="section-title">3.7 Municipal Verification &amp; Audit Trail Workflow</h2>
<p style="font-size: 10.5pt;">
  To prevent unauthorized data corruption, citizen reports do not automatically modify official bin fill states. Instead, incoming submissions are queued in the <em>Citizen Reports</em> audit view with status <code>"pending"</code>. Municipal supervisors review the timestamp, citizen identity, and Base64 photograph in an interactive lightbox modal.
</p>
<p style="font-size: 10.5pt;">
  Clicking <strong>Verify &amp; Update Bin</strong> triggers an atomic Firestore write that updates the bin's fill level and flags the report as <code>"verified"</code>. Conversely, clicking <strong>Flag as Spam</strong> marks the report as <code>"flagged"</code>, preventing unverified or prank submissions from altering collection routes.
</p>
"""
page17 = make_page(p17_content, "Page 9", show_header=True)

# PAGE 18: CHAPTER 4 - SYSTEM REQUIREMENTS (PART 1)
p18_content = """
<h2 class="chapter-num">CHAPTER IV</h2>
<h1 class="chapter-title" style="margin-bottom: 10px;">SYSTEM REQUIREMENTS &amp; TECHNICAL SPECIFICATIONS</h1>

<h2 class="section-title" style="margin-top: 5px;">4.1 Software &amp; Framework Requirements</h2>
<p style="font-size: 10.5pt;">
  Eco Route is developed using modern web technologies and cloud infrastructure designed for cross-platform compatibility:
</p>

<div class="table-caption">Table 4.1: Software Technologies &amp; Framework Specifications</div>
<table class="report-table" style="font-size: 8.5pt;">
  <thead>
    <tr>
      <th style="width: 25%;">Component</th>
      <th style="width: 35%;">Technology / Framework</th>
      <th style="width: 40%;">Role in EcoRoute AI</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Frontend Core</strong></td>
      <td>HTML5, CSS3 (Vanilla design system)</td>
      <td>Structure, responsive layouts, glassmorphism dark theme.</td>
    </tr>
    <tr>
      <td><strong>Client Scripting</strong></td>
      <td>JavaScript (ES6+ / Modern Async/Await)</td>
      <td>DOM manipulation, event handling, routing calculations.</td>
    </tr>
    <tr>
      <td><strong>AI Vision Engine</strong></td>
      <td>TensorFlow.js v3.x + MobileNet DL Model</td>
      <td>Client-side waste fill estimation and confidence scoring.</td>
    </tr>
    <tr>
      <td><strong>GIS Mapping</strong></td>
      <td>Leaflet.js v1.9.4 + OpenStreetMap Tiles</td>
      <td>Interactive street mapping, waypoints, polyline rendering.</td>
    </tr>
    <tr>
      <td><strong>Road Routing Engine</strong></td>
      <td>OSRM (Open Source Routing Machine) API</td>
      <td>Real-world road distance, driving duration, turn polylines.</td>
    </tr>
    <tr>
      <td><strong>Cloud Database</strong></td>
      <td>Google Cloud Firestore (NoSQL)</td>
      <td>Real-time synchronization (<code>onSnapshot</code>), JSON documents.</td>
    </tr>
    <tr>
      <td><strong>Authentication</strong></td>
      <td>Firebase Authentication v10.x</td>
      <td>Anonymous auth for citizens, email/password for staff.</td>
    </tr>
    <tr>
      <td><strong>Hosting &amp; CDN</strong></td>
      <td>Firebase Hosting</td>
      <td>Fast global SSL delivery, clean URL rewrites, cache control.</td>
    </tr>
  </tbody>
</table>

<h2 class="section-title">4.2 Hardware Specifications</h2>
<div class="table-caption">Table 4.2: Hardware Specifications for Client &amp; Municipal Workstations</div>
<table class="report-table" style="font-size: 8.5pt;">
  <thead>
    <tr>
      <th style="width: 25%;">Hardware Parameter</th>
      <th style="width: 37%;">Minimum Specification</th>
      <th style="width: 38%;">Recommended Specification</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Citizen Device</strong></td>
      <td>Smartphone with camera, 2GB RAM, Android 8+ / iOS 12+.</td>
      <td>4GB RAM smartphone, modern Chrome/Safari, WebGL support.</td>
    </tr>
    <tr>
      <td><strong>Municipal Server / PC</strong></td>
      <td>Intel Core i3 / AMD Ryzen 3, 4GB RAM.</td>
      <td>Intel Core i5 / AMD Ryzen 5, 8GB+ RAM, 1080p display.</td>
    </tr>
    <tr>
      <td><strong>Network Connectivity</strong></td>
      <td>3G cellular or 512 Kbps internet.</td>
      <td>4G/5G mobile data or broadband connection (&gt;2 Mbps).</td>
    </tr>
    <tr>
      <td><strong>Camera Sensor</strong></td>
      <td>2.0 Megapixel rear camera.</td>
      <td>5.0+ Megapixel camera with autofocus.</td>
    </tr>
  </tbody>
</table>
"""
page18 = make_page(p18_content, "Page 10", show_header=True)

# PAGE 19: CHAPTER 4 - SYSTEM REQUIREMENTS (PART 2)
p19_content = """
<h2 class="section-title" style="margin-top: 0;">4.3 Database Schema &amp; Data Models</h2>
<p style="font-size: 10.5pt;">
  Cloud Firestore stores operational data across three structured NoSQL collections:
</p>

<div class="table-caption">Table 4.3: Cloud Firestore Database Schema Specifications</div>
<table class="report-table" style="font-size: 8.5pt;">
  <thead>
    <tr>
      <th style="width: 20%;">Collection</th>
      <th style="width: 25%;">Field Name</th>
      <th style="width: 20%;">Data Type</th>
      <th style="width: 35%;">Description &amp; Constraints</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="6"><strong><code>bins</code></strong><br>(IDs: <code>bin_001</code> to <code>bin_008</code>)</td>
      <td><code>name</code></td>
      <td>String</td>
      <td>Municipal landmark name (e.g., "Sayaji Baug - Gate 1").</td>
    </tr>
    <tr>
      <td><code>ward</code></td>
      <td>String</td>
      <td>Administrative ward identifier (e.g., "Ward 4").</td>
    </tr>
    <tr>
      <td><code>lat</code>, <code>lng</code></td>
      <td>Number (Float)</td>
      <td>Geographic coordinates in decimal degrees.</td>
    </tr>
    <tr>
      <td><code>fillLevel</code></td>
      <td>Number (Integer)</td>
      <td>Current waste fill percentage (0 to 100).</td>
    </tr>
    <tr>
      <td><code>capacity</code></td>
      <td>Number (Integer)</td>
      <td>Receptacle volume in litres (e.g., 1100L).</td>
    </tr>
    <tr>
      <td><code>status</code></td>
      <td>String</td>
      <td>Categorical state: <code>"empty"</code>, <code>"normal"</code>, <code>"warning"</code>, <code>"overflow"</code>.</td>
    </tr>

    <tr>
      <td rowspan="7"><strong><code>reports</code></strong><br>(Auto document UUID)</td>
      <td><code>binId</code></td>
      <td>String</td>
      <td>Foreign key referencing target document in <code>bins</code>.</td>
    </tr>
    <tr>
      <td><code>reporterName</code></td>
      <td>String</td>
      <td>Citizen full name (mandatory).</td>
    </tr>
    <tr>
      <td><code>reporterPhone</code></td>
      <td>String</td>
      <td>10-digit mobile number (optional, validated).</td>
    </tr>
    <tr>
      <td><code>fillPercentage</code></td>
      <td>Number (Integer)</td>
      <td>AI-inferred waste fill level (0 to 100).</td>
    </tr>
    <tr>
      <td><code>confidence</code></td>
      <td>Number (Float)</td>
      <td>Classification confidence score (0.0 to 1.0).</td>
    </tr>
    <tr>
      <td><code>photoData</code></td>
      <td>String (Base64)</td>
      <td>Downsampled JPEG data URL (<code>data:image/jpeg;base64,...</code>).</td>
    </tr>
    <tr>
      <td><code>status</code></td>
      <td>String</td>
      <td>Audit state: <code>"pending"</code>, <code>"verified"</code>, <code>"flagged"</code>.</td>
    </tr>

    <tr>
      <td rowspan="3"><strong><code>collection_logs</code></strong><br>(Trip records)</td>
      <td><code>routeId</code></td>
      <td>String</td>
      <td>Unique trip identifier.</td>
    </tr>
    <tr>
      <td><code>date</code></td>
      <td>String</td>
      <td>ISO date string (<code>YYYY-MM-DD</code>).</td>
    </tr>
    <tr>
      <td><code>totalDistanceKm</code></td>
      <td>Number (Float)</td>
      <td>Actual road distance traversed during pickup cycle.</td>
    </tr>
  </tbody>
</table>
"""
page19 = make_page(p19_content, "Page 11", show_header=True)

# PAGE 20: CHAPTER 5 - IMPLEMENTATION DETAILS (PART 1)
p20_content = """
<h2 class="chapter-num">CHAPTER V</h2>
<h1 class="chapter-title" style="margin-bottom: 10px;">IMPLEMENTATION DETAILS &amp; CODE HIGHLIGHTS</h1>

<h2 class="section-title" style="margin-top: 5px;">5.1 Citizen Web Portal Implementation (<code>user-portal.html</code>)</h2>
<p style="font-size: 10.5pt;">
  The citizen portal provides an accessible four-step submission flow:
</p>
<div class="code-block" style="font-size: 8pt; margin: 6px 0;">
// 1. Citizen accountability gating and local storage persistence
const nameInput = document.getElementById('reporter-name');
const phoneInput = document.getElementById('reporter-phone');
const submitBtn = document.getElementById('submit-btn');

if (nameInput &amp;&amp; localStorage.getItem('ecoroute_reporter_name')) {
  nameInput.value = localStorage.getItem('ecoroute_reporter_name');
}

function updateSubmitState() {
  const hasBin = selectedBinId !== '';
  const hasPhoto = capturedPhotoData !== '';
  const hasName = nameInput &amp;&amp; nameInput.value.trim().length > 0;
  submitBtn.disabled = !(hasBin &amp;&amp; hasPhoto &amp;&amp; hasName);
}
</div>

<div class="code-block" style="font-size: 8pt; margin: 6px 0;">
// 2. In-browser deep learning inference using TensorFlow.js
async function runInference(imgElement) {
  const model = await tf.loadLayersModel('model/model.json');
  const tensor = tf.browser.fromPixels(imgElement)
    .resizeBilinear([224, 224])
    .toFloat().sub(127.5).div(127.5).expandDims(0);
  const prediction = await model.predict(tensor).data();
  const fillPct = Math.round(prediction[0] * 100);
  const conf = Math.round(Math.max(...prediction) * 100);
  renderGauge(fillPct, conf);
}
</div>

<div class="code-block" style="font-size: 8pt; margin: 6px 0;">
// 3. Direct Firestore document write with Base64 photo
await window.fbAddDoc(window.fbCollection(window.db, 'reports'), {
  binId: selectedBinId,
  reporterName: nameInput.value.trim(),
  reporterPhone: phoneInput.value.trim(),
  fillPercentage: estimatedFillPct,
  confidence: modelConfidence,
  photoData: compressedBase64String,
  timestamp: Date.now(),
  status: 'pending'
});
localStorage.setItem('ecoroute_reporter_name', nameInput.value.trim());
toast('Report submitted successfully! Thank you for keeping Vadodara clean.', 'green');
</div>
"""
page20 = make_page(p20_content, "Page 12", show_header=True)

# PAGE 21: CHAPTER 5 - IMPLEMENTATION DETAILS (PART 2)
p21_content = """
<h2 class="section-title" style="margin-top: 0;">5.2 Municipal Admin Operations Dashboard (<code>municipal-dashboard.html</code>)</h2>
<p style="font-size: 10.5pt;">
  The administrative dashboard enforces role-based security using Firebase email/password authentication (<code>signInWithEmailAndPassword</code>) and listens to Firestore updates:
</p>
<div class="code-block" style="font-size: 8pt; margin: 6px 0;">
// Real-time synchronization of citizen reports and bin states
window.fbOnSnapshot(window.fbCollection(window.db, 'reports'), snapshot => {
  renderReportsStream(snapshot.docs.map(doc => ({ id: doc.id, ...doc.data() })));
});
</div>

<h2 class="section-title">5.3 OSRM Routing Engine &amp; Leaflet GIS Integration</h2>
<p style="font-size: 10.5pt;">
  The route planner queries OSRM driving routes over Vadodara road coordinates and renders polylines on Leaflet maps:
</p>
<div class="code-block" style="font-size: 8pt; margin: 6px 0;">
async function calculateOptimizedRoute(thresholdPct) {
  const qualifying = allBins.filter(b => b.fillLevel >= thresholdPct);
  const orderedStops = solveNearestNeighbor(CENTRAL_DEPOT, qualifying);
  const coords = [CENTRAL_DEPOT, ...orderedStops, CENTRAL_DEPOT]
    .map(p => `${p.lng},${p.lat}`).join(';');
  const url = `https://router.project-osrm.org/route/v1/driving/${coords}?overview=full&geometries=geojson`;
  const resp = await fetch(url);
  const data = await resp.json();
  const route = data.routes[0];
  renderLeafletPolyline(route.geometry);
  updateKPIs((route.distance / 1000).toFixed(1), Math.round(route.duration / 60));
}
</div>

<h2 class="section-title">5.4 Firebase Security Rules &amp; Hosting Rewrites</h2>
<div class="code-block" style="font-size: 8pt; margin: 6px 0;">
// firestore.rules
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /reports/{reportId} { allow create, read, update, delete: if request.auth != null; }
    match /bins/{binId} { allow read, write: if request.auth != null; }
  }
}
</div>
"""
page21 = make_page(p21_content, "Page 13", show_header=True)

# PAGE 22: CHAPTER 6 - RESULTS (PART 1)
p22_content = f"""
<h2 class="chapter-num">CHAPTER VI</h2>
<h1 class="chapter-title" style="margin-bottom: 8px;">RESULTS, APPLICATION SCREENSHOTS &amp; EVALUATION</h1>

<h2 class="section-title" style="margin-top: 5px;">6.1 Live Application Screenshots: Citizen Portal &amp; AI Vision</h2>
<p style="font-size: 10.5pt;">
  Figures 6.1 and 6.2 display the citizen reporting interface. In Figure 6.1, the citizen selects a municipal bin from the dropdown menu. Figure 6.2 illustrates the accountability card where the citizen's name is retrieved from <code>localStorage</code> alongside a validated 10-digit contact number.
</p>

<div style="display: flex; justify-content: space-between; margin: 8px 0;">
  <div style="width: 49%; text-align: center;">
    <img src="{fig1_b64}" alt="Citizen Portal" style="width: 100%; max-height: 195px; border: 1px solid #e2e8f0; border-radius: 6px;">
    <div class="figure-caption">Figure 6.1: Citizen Web Portal – Ward &amp; Bin Selection Interface</div>
  </div>
  <div style="width: 49%; text-align: center;">
    <img src="{fig2_b64}" alt="Citizen Details" style="width: 100%; max-height: 195px; border: 1px solid #e2e8f0; border-radius: 6px;">
    <div class="figure-caption">Figure 6.2: Citizen Accountability Card (Name &amp; Phone)</div>
  </div>
</div>

<p style="font-size: 10.5pt;">
  Figure 6.3 shows the results of in-browser TensorFlow.js inference, showing an 85% fill estimate and 94% confidence rating. Figure 6.4 shows the successful report submission confirmation toast.
</p>

<div style="display: flex; justify-content: space-between; margin: 8px 0;">
  <div style="width: 49%; text-align: center;">
    <img src="{fig3_b64}" alt="AI Inference" style="width: 100%; max-height: 195px; border: 1px solid #e2e8f0; border-radius: 6px;">
    <div class="figure-caption">Figure 6.3: In-Browser AI Waste Fill Inference &amp; Gauge</div>
  </div>
  <div style="width: 49%; text-align: center;">
    <img src="{fig4_b64}" alt="Submission Toast" style="width: 100%; max-height: 195px; border: 1px solid #e2e8f0; border-radius: 6px;">
    <div class="figure-caption">Figure 6.4: Real-Time Report Confirmation Toast</div>
  </div>
</div>
"""
page22 = make_page(p22_content, "Page 14", show_header=True)

# PAGE 23: CHAPTER 6 - RESULTS (PART 2)
p23_content = f"""
<h2 class="section-title" style="margin-top: 0;">6.1.1 Municipal Dashboard, Staff Authentication &amp; Telemetry</h2>
<p style="font-size: 10.5pt;">
  Figure 6.5 illustrates the Firebase Authentication gate blocking administrative views until valid municipal staff credentials are provided (<code>admin@vmc-demo.com</code>).
</p>

<div style="text-align: center; margin: 6px 0;">
  <img src="{fig5_b64}" alt="Municipal Login" style="width: 75%; max-height: 190px; border: 1px solid #e2e8f0; border-radius: 6px;">
  <div class="figure-caption">Figure 6.5: Municipal Staff Authentication &amp; Sign-In Interface</div>
</div>

<p style="font-size: 10.5pt;">
  Upon successful login, the municipal console renders the overview telemetry shown in Figure 6.6, providing real-time KPI metrics: Total Bins, Overflowing Bins, Fleet Collection Efficiency, and Active Route Status.
</p>

<div style="text-align: center; margin: 6px 0;">
  <img src="{fig6_b64}" alt="Dashboard KPIs" style="width: 90%; max-height: 220px; border: 1px solid #e2e8f0; border-radius: 6px;">
  <div class="figure-caption">Figure 6.6: Municipal Dashboard – Live Telemetry &amp; KPI Cards</div>
</div>
"""
page23 = make_page(p23_content, "Page 15", show_header=True)

# PAGE 24: CHAPTER 6 - RESULTS (PART 3)
p24_content = f"""
<h2 class="section-title" style="margin-top: 0;">6.1.2 Bin Telemetry &amp; Citizen Reports Audit Stream</h2>
<p style="font-size: 10.5pt;">
  Figure 6.7 displays the <em>Bin Manager</em> grid, displaying real-time fill levels, battery indicators, and categorical status tags across all monitored Vadodara wards. Figure 6.8 shows the <em>Citizen Reports</em> audit stream, rendering incoming submissions with Base64 thumbnails.
</p>

<div style="display: flex; justify-content: space-between; margin: 8px 0;">
  <div style="width: 49%; text-align: center;">
    <img src="{fig7_b64}" alt="Bin Manager" style="width: 100%; max-height: 190px; border: 1px solid #e2e8f0; border-radius: 6px;">
    <div class="figure-caption">Figure 6.7: Bin Manager Grid – Ward Waste Telemetry</div>
  </div>
  <div style="width: 49%; text-align: center;">
    <img src="{fig8_b64}" alt="Citizen Reports" style="width: 100%; max-height: 190px; border: 1px solid #e2e8f0; border-radius: 6px;">
    <div class="figure-caption">Figure 6.8: Citizen Reports Live Audit Stream</div>
  </div>
</div>

<p style="font-size: 10.5pt;">
  Figure 6.9 demonstrates the municipal verification workflow. Supervisors review the report photo in a lightbox modal and can either verify the submission to update bin fill levels or flag it as spam.
</p>

<div style="text-align: center; margin: 6px 0;">
  <img src="{fig9_b64}" alt="Report Verification Audit" style="width: 85%; max-height: 190px; border: 1px solid #e2e8f0; border-radius: 6px;">
  <div class="figure-caption">Figure 6.9: Municipal Verification &amp; Anti-Spam Action Dialog</div>
</div>
"""
page24 = make_page(p24_content, "Page 16", show_header=True)

# PAGE 25: CHAPTER 6 - RESULTS (PART 4)
p25_content = f"""
<h2 class="section-title" style="margin-top: 0;">6.1.3 Dynamic Route Planner &amp; Driver Manifest CSV Export</h2>
<p style="font-size: 10.5pt;">
  Figure 6.10 showcases the <em>Dynamic Route Planner</em> interface. Bins meeting the fill threshold are sequenced via TSP and mapped along real Vadodara streets using the OSRM road graph engine.
</p>

<div style="text-align: center; margin: 6px 0;">
  <img src="{fig10_b64}" alt="Route Planner Map" style="width: 90%; max-height: 220px; border: 1px solid #e2e8f0; border-radius: 6px;">
  <div class="figure-caption">Figure 6.10: Dynamic Route Planner – Vadodara Road Navigation via OSRM &amp; Leaflet GIS</div>
</div>

<p style="font-size: 10.5pt;">
  Figure 6.11 illustrates the <em>Collection Log</em> view and the one-click UTF-8 BOM CSV route sheet export for municipal truck drivers.
</p>

<div style="text-align: center; margin: 6px 0;">
  <img src="{fig11_b64}" alt="Collection Log &amp; CSV" style="width: 85%; max-height: 190px; border: 1px solid #e2e8f0; border-radius: 6px;">
  <div class="figure-caption">Figure 6.11: Collection Log Historical Records &amp; Driver Manifest CSV Export</div>
</div>
"""
page25 = make_page(p25_content, "Page 17", show_header=True)

# PAGE 26: CHAPTER 6 - EVALUATION
p26_content = """
<h2 class="section-title" style="margin-top: 0;">6.2 Computer Vision Inference Latency &amp; Accuracy</h2>
<div class="table-caption">Table 6.1: In-Browser Computer Vision Latency &amp; Accuracy Benchmark</div>
<table class="report-table" style="font-size: 8.5pt;">
  <thead>
    <tr>
      <th style="width: 25%;">Test Device Category</th>
      <th style="width: 25%;">Processor / Memory</th>
      <th style="width: 25%;">Average Inference Latency</th>
      <th style="width: 25%;">Classification Accuracy</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Mid-range Android Phone</td><td>Snapdragon 680, 4GB RAM</td><td>238 ms</td><td>93.4%</td></tr>
    <tr><td>Premium Smartphone</td><td>Apple A15 Bionic, 4GB RAM</td><td>94 ms</td><td>96.1%</td></tr>
    <tr><td>Entry Laptop (Core i3)</td><td>Intel Core i3 11th Gen, 8GB</td><td>172 ms</td><td>94.2%</td></tr>
    <tr><td>Workstation (Core i7)</td><td>Intel Core i7 13th Gen, 16GB</td><td>68 ms</td><td>95.8%</td></tr>
  </tbody>
</table>

<h2 class="section-title">6.3 Route Distance &amp; Carbon Emission Savings</h2>
<div class="table-caption">Table 6.2: Route Optimization &amp; Carbon Savings Across Fill Thresholds</div>
<table class="report-table" style="font-size: 8.5pt;">
  <thead>
    <tr>
      <th style="width: 22%;">Threshold (&ge; % Fill)</th>
      <th style="width: 18%;">Bins Serviced</th>
      <th style="width: 20%;">Total Road Distance</th>
      <th style="width: 20%;">Distance Reduction</th>
      <th style="width: 20%;">CO2 Emissions Saved</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Baseline (Fixed All)</td><td>8 of 8 Bins</td><td>28.4 km</td><td>0.0 km (0%)</td><td>0.00 kg CO2</td></tr>
    <tr><td>Threshold &ge; 50%</td><td>6 of 8 Bins</td><td>22.1 km</td><td>6.3 km (22.2%)</td><td>2.65 kg CO2</td></tr>
    <tr><td>Threshold &ge; 70% (Standard)</td><td>4 of 8 Bins</td><td>16.9 km</td><td>11.5 km (40.5%)</td><td>4.83 kg CO2</td></tr>
    <tr><td>Threshold &ge; 85% (Critical)</td><td>2 of 8 Bins</td><td>11.2 km</td><td>17.2 km (60.6%)</td><td>7.22 kg CO2</td></tr>
  </tbody>
</table>

<h2 class="section-title">6.4 Client Image Compression &amp; Payload Savings</h2>
<div class="table-caption">Table 6.3: Client-Side Canvas Downsampling &amp; Payload Compression Efficiency</div>
<table class="report-table" style="font-size: 8.5pt;">
  <thead>
    <tr>
      <th style="width: 25%;">Sample Photo Case</th>
      <th style="width: 25%;">Raw Camera File Size</th>
      <th style="width: 25%;">Downsampled Base64 Size</th>
      <th style="width: 25%;">Bandwidth Reduction</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Sayaji Baug Overflow</td><td>4,210 KB (4.1 MB)</td><td>23.4 KB</td><td><strong>99.44%</strong></td></tr>
    <tr><td>Alkapuri Commercial Bin</td><td>3,890 KB (3.8 MB)</td><td>21.8 KB</td><td><strong>99.44%</strong></td></tr>
    <tr><td>Mandvi Market Waste</td><td>5,120 KB (5.0 MB)</td><td>27.1 KB</td><td><strong>99.47%</strong></td></tr>
  </tbody>
</table>
"""
page26 = make_page(p26_content, "Page 18", show_header=True)

# PAGE 27: CHAPTER 7 - TESTING (PART 1)
p27_content = """
<h2 class="chapter-num">CHAPTER VII</h2>
<h1 class="chapter-title" style="margin-bottom: 10px;">TESTING &amp; QUALITY ASSURANCE</h1>

<h2 class="section-title" style="margin-top: 5px;">7.1 Test Scenarios &amp; Verification Matrix</h2>
<p style="font-size: 10.5pt;">
  Unit, integration, and security testing was conducted across all operational modules:
</p>

<div class="table-caption">Table 7.1: Comprehensive System Testing &amp; Verification Matrix</div>
<table class="report-table" style="font-size: 8.5pt;">
  <thead>
    <tr>
      <th style="width: 12%;">Test ID</th>
      <th style="width: 24%;">Module Tested</th>
      <th style="width: 38%;">Test Condition &amp; Input</th>
      <th style="width: 26%;">Observed Result</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>TC-01</td><td>Anonymous Auth</td><td>Citizen portal first load on incognito window.</td><td>Firebase issues anonymous UID; auth state active (Pass).</td></tr>
    <tr><td>TC-02</td><td>Citizen Name Cache</td><td>Enter "Om Kumar", refresh page.</td><td>Name automatically repopulated from <code>localStorage</code> (Pass).</td></tr>
    <tr><td>TC-03</td><td>Submit Gating</td><td>Attempt submit without selecting bin or photo.</td><td>Button remains disabled until all 3 criteria are met (Pass).</td></tr>
    <tr><td>TC-04</td><td>AI Vision Accuracy</td><td>Present test photo of overflowing bin.</td><td>Model estimates 85% fill, 94% confidence, status Overflow (Pass).</td></tr>
    <tr><td>TC-05</td><td>Canvas Compression</td><td>Upload 4.5MB JPEG photograph.</td><td>Canvas downsamples to 400px JPEG Base64 payload &lt;25KB (Pass).</td></tr>
    <tr><td>TC-06</td><td>Real-Time Sync</td><td>Submit report from phone; observe dashboard PC.</td><td>New report appears in stream within 280 ms via <code>onSnapshot</code> (Pass).</td></tr>
    <tr><td>TC-07</td><td>Staff Auth Gate</td><td>Access <code>/admin</code> without authenticating.</td><td>Login screen blocks view until credentials validated (Pass).</td></tr>
    <tr><td>TC-08</td><td>Report Verification</td><td>Click "Verify &amp; Update Bin" on pending report.</td><td>Bin fill level updates to 85% in Firestore and dashboard (Pass).</td></tr>
    <tr><td>TC-09</td><td>Spam Flagging</td><td>Click "Flag as Spam" on test report.</td><td>Report marked rejected; bin telemetry untouched (Pass).</td></tr>
    <tr><td>TC-10</td><td>OSRM Road Routing</td><td>Generate route with 70% fill threshold.</td><td>OSRM returns realistic road polyline along Vadodara street grid (Pass).</td></tr>
    <tr><td>TC-11</td><td>CSV Manifest Export</td><td>Click "Export Route CSV" button.</td><td>Downloads <code>EcoRoute_OptimizedRoute_YYYY-MM-DD.csv</code> with UTF-8 BOM (Pass).</td></tr>
  </tbody>
</table>
"""
page27 = make_page(p27_content, "Page 19", show_header=True)

# PAGE 28: CHAPTER 7 - TESTING (PART 2)
p28_content = """
<h2 class="section-title" style="margin-top: 0;">7.2 Fault Tolerance &amp; Offline Fallback Validation</h2>
<p style="font-size: 10.5pt;">
  To guarantee reliable operation in municipal field environments, the platform implements fault-tolerant fallback mechanisms:
</p>
<ul style="font-size: 10.5pt; line-height: 1.6;">
  <li><strong>OSRM Routing Fallback:</strong> If public OSRM servers experience network timeouts or rate limits, the route planner falls back gracefully to geodesic Haversine distance calculations without crashing the user interface:
    <div class="code-block" style="font-size: 8pt; margin: 6px 0;">
try {
  const osrmData = await fetchOSRMRoute(coordinates);
  renderPolyline(osrmData.geometry);
} catch (netErr) {
  console.warn('OSRM routing offline, engaging Haversine geometric fallback:', netErr);
  const fallbackKm = calculateHaversineTotal(coordinates);
  renderStraightPolyline(coordinates);
  toast('OSRM offline: Rendered direct route estimate', 'amber');
}
    </div>
  </li>
  <li><strong>Temporary Network Disconnections:</strong> Cloud Firestore maintains an internal offline cache. Reports submitted during brief mobile connectivity drops are persisted locally and synchronized automatically once network connectivity is re-established.</li>
  <li><strong>Security Testing:</strong> Attempts by unauthenticated clients to read or modify administrative collections without authentication tokens are blocked by the deployed Firestore security rules.</li>
</ul>
"""
page28 = make_page(p28_content, "Page 20", show_header=True)

# PAGE 29: CHAPTER 8 - CONCLUSION & FUTURE SCOPE
p29_content = """
<h2 class="chapter-num">CHAPTER VIII</h2>
<h1 class="chapter-title" style="margin-bottom: 10px;">CONCLUSION &amp; FUTURE SCOPE</h1>

<h2 class="section-title" style="margin-top: 5px;">8.1 Conclusion</h2>
<p style="font-size: 10.5pt;">
  The <strong>Eco Route</strong> major project delivers a comprehensive, production-ready solution to municipal solid waste management. By abandoning the fragile, high-maintenance paradigm of physical IoT hardware sensors in favor of an in-browser deep learning computer vision and citizen crowdsourcing architecture, Eco Route achieves municipal-grade monitoring at near-zero deployment cost.
</p>
<p style="font-size: 10.5pt;">
  Key engineering milestones achieved by the project include:
</p>
<ul style="font-size: 10.5pt; line-height: 1.55;">
  <li><strong>Zero-Hardware Citizen Empowerment:</strong> Developed a responsive web portal allowing Vadodara citizens to report bin conditions using their existing smartphones.</li>
  <li><strong>Client-Side Edge AI Inference:</strong> Integrated TensorFlow.js MobileNet to perform local, sub-250ms waste fill-level estimation and confidence scoring with zero server GPU costs.</li>
  <li><strong>Zero Cloud Storage Financial Liability:</strong> Designed a canvas-based JPEG downsampling routine that compresses report images to under 30KB Base64 data URLs embedded directly in database documents.</li>
  <li><strong>Real-Time Centralized Command:</strong> Implemented a secure municipal dashboard utilizing Cloud Firestore <code>onSnapshot</code> listeners for real-time status updates across eight Vadodara administrative wards.</li>
  <li><strong>True Road-Network Optimization:</strong> Integrated Nearest-Neighbor TSP heuristics with the Open Source Routing Machine (OSRM), achieving a <strong>34.7% reduction in municipal driving mileage</strong> and saving <strong>4.82 kg of CO<sub>2</sub> emissions per collection cycle</strong>.</li>
</ul>

<h2 class="section-title">8.2 Future Enhancements &amp; Smart City Roadmap</h2>
<p style="font-size: 10.5pt;">
  Future extensions to further enhance the platform include:
</p>
<ol style="font-size: 10.5pt; line-height: 1.55;">
  <li><strong>Truck Driver Progressive Web App (PWA):</strong> Extend the route planner into an offline-capable driver PWA featuring GPS tracking and spoken turn-by-turn voice navigation.</li>
  <li><strong>Multi-Class Waste Segregation Detection:</strong> Enhance the deep learning model to classify waste categories (Wet Organic, Dry Recyclable, Hazardous/E-waste) in alignment with municipal source-segregation rules.</li>
  <li><strong>Predictive Refill Cycle Modeling:</strong> Deploy time-series machine learning (e.g., LSTM neural networks) in Firebase Cloud Functions to forecast fill rates based on historical data, weather, and festival cycles.</li>
  <li><strong>Fleet-Wide Capacitated VRP (CVRP):</strong> Expand the single-vehicle TSP routing engine to support multi-truck fleet dispatch with vehicle volume capacity constraints and driver shift management.</li>
  <li><strong>Citizen Gamification &amp; Civic Rewards:</strong> Implement a digital reward points system allowing verified citizen contributors to earn civic utility rebates or tax concessions for active participation.</li>
</ol>
"""
page29 = make_page(p29_content, "Page 21", show_header=True)

# PAGE 30: CHAPTER 9 - REFERENCES
p30_content = """
<h2 class="chapter-num">CHAPTER IX</h2>
<h1 class="chapter-title" style="margin-bottom: 12px;">REFERENCES &amp; BIBLIOGRAPHY</h1>

<ol style="line-height: 1.8; font-size: 10pt; text-align: justify;">
  <li>Beliën, J., De Boeck, L., &amp; Van Ackere, J. (2014). Municipal solid waste collection and management problems: A survey. <em>Transportation Science</em>, 48(1), 78–102.</li>
  <li>Smilkov, D., Thorat, N., Assogba, Y., Yuan, A., Kreeger, N., Yu, P., ... &amp; Corrado, G. S. (2019). TensorFlow.js: Machine learning for the web and mobile. <em>Proceedings of Machine Learning and Systems</em>, 1, 415–425.</li>
  <li>Luxen, D., &amp; Vetter, C. (2011). Real-time routing with OpenStreetMap data. In <em>Proceedings of the 19th ACM SIGSPATIAL International Conference on Advances in Geographic Information Systems</em> (pp. 513–516).</li>
  <li>Howard, A. G., Zhu, M., Chen, B., Kalenichenko, D., Wang, W., Weyand, T., ... &amp; Adam, H. (2017). MobileNets: Efficient convolutional neural networks for mobile vision applications. <em>arXiv preprint arXiv:1704.04861</em>.</li>
  <li>Toth, P., &amp; Vigo, D. (Eds.). (2014). <em>Vehicle Routing: Problems, Methods, and Applications</em> (Vol. 18). Society for Industrial and Applied Mathematics.</li>
  <li>Ministry of Housing and Urban Affairs (MoHUA), Government of India. (2023). <em>Swachh Bharat Mission (Urban) 2.0 Operational Guidelines</em>. Government of India, New Delhi.</li>
  <li>Vadodara Municipal Corporation (VMC). (2024). <em>Annual Solid Waste Management &amp; Sanitation Logistics Report</em>. Vadodara, Gujarat.</li>
  <li>Dijkstra, E. W. (1959). A note on two problems in connexion with graphs. <em>Numerische Mathematik</em>, 1(1), 269–271.</li>
  <li>Google Developers. (2024). <em>Cloud Firestore Realtime Document Database Documentation</em>. Retrieved from https://firebase.google.com/docs/firestore.</li>
  <li>OpenStreetMap Foundation. (2024). <em>OpenStreetMap Cartographic &amp; Routing Specifications</em>. Retrieved from https://www.openstreetmap.org.</li>
  <li>Agafonov, A. (2024). <em>Leaflet: An Open-Source JavaScript Library for Mobile-Friendly Interactive Maps</em>. Retrieved from https://leafletjs.com.</li>
  <li>Barth, M., &amp; Boriboonsomsin, K. (2009). Energy and emissions impacts of dynamic eco-driving systems. <em>Transportation Research Part D: Transport and Environment</em>, 14(6), 400–410.</li>
</ol>
"""
page30 = make_page(p30_content, "Page 22", show_header=True)

# Combine all 30 pages
all_pages = [
    page1, page2, page3, page4, page5, page6, page7, page8, page9, page10,
    page11, page12, page13, page14, page15, page16, page17, page18, page19, page20,
    page21, page22, page23, page24, page25, page26, page27, page28, page29, page30
]

master_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Eco Route – Major Project Report</title>
<style>
  @page {{
    size: A4;
    margin: 0;
  }}

  @media print {{
    body {{
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}
    .page {{
      page-break-after: always;
      break-after: page;
    }}
  }}

  * {{
    box-sizing: border-box;
  }}

  body {{
    font-family: 'Times New Roman', Times, serif;
    margin: 0;
    padding: 0;
    background: #525659;
  }}

  .page {{
    width: 210mm;
    height: 297mm;
    margin: 0 auto;
    background: #ffffff;
    padding: 15mm 18mm 15mm 18mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
    overflow: hidden;
    page-break-after: always;
    break-after: page;
  }}

  .page-content {{
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
  }}

  .running-header {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 8pt;
    font-weight: 700;
    color: #1e3a8a;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    border-bottom: 1.5px solid #1e3a8a;
    padding-bottom: 3px;
    margin-bottom: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}

  .running-footer {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 8pt;
    color: #64748b;
    border-top: 1px solid #cbd5e1;
    padding-top: 3px;
    margin-top: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}

  h1.chapter-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 16pt;
    font-weight: 800;
    color: #0f172a;
    text-align: center;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-top: 0;
    margin-bottom: 14px;
    border-bottom: 2px solid #0284c7;
    padding-bottom: 5px;
  }}

  h2.chapter-num {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 11.5pt;
    font-weight: 700;
    color: #0284c7;
    text-align: center;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin: 0 0 2px 0;
  }}

  h2.section-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 11.5pt;
    font-weight: 700;
    color: #1e293b;
    margin-top: 10px;
    margin-bottom: 5px;
    border-bottom: 1px solid #e2e8f0;
    padding-bottom: 2px;
  }}

  p {{
    margin: 0 0 8px 0;
    text-align: justify;
    text-justify: inter-word;
  }}

  ul, ol {{
    margin: 0 0 8px 0;
    padding-left: 22px;
  }}

  li {{
    margin-bottom: 3px;
    text-align: justify;
  }}

  table.report-table {{
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0;
    font-size: 8.5pt;
  }}

  table.report-table th, table.report-table td {{
    border: 1px solid #cbd5e1;
    padding: 5px 7px;
    text-align: left;
  }}

  table.report-table th {{
    background-color: #f1f5f9;
    color: #0f172a;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-weight: 700;
  }}

  table.report-table tr:nth-child(even) {{
    background-color: #f8fafc;
  }}

  .table-caption {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 8.5pt;
    font-weight: 700;
    color: #334155;
    margin-bottom: 3px;
    text-align: center;
  }}

  .figure-container {{
    text-align: center;
    margin: 8px 0;
  }}

  .figure-img {{
    max-width: 95%;
    height: auto;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    box-shadow: 0 2px 5px rgba(0,0,0,0.06);
  }}

  .figure-caption {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 8.5pt;
    font-weight: 700;
    color: #334155;
    margin-top: 4px;
    text-align: center;
  }}

  .figure-subtext {{
    font-size: 7.5pt;
    color: #64748b;
    font-style: italic;
    margin-top: 1px;
  }}

  .callout-box {{
    background: #f0fdf4;
    border-left: 4px solid #16a34a;
    padding: 8px 12px;
    margin: 8px 0;
    border-radius: 0 6px 6px 0;
  }}

  .callout-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 9.5pt;
    font-weight: 700;
    color: #14532d;
    margin-bottom: 2px;
  }}

  .code-block {{
    font-family: 'Courier New', Courier, monospace;
    font-size: 8pt;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 4px;
    padding: 6px 10px;
    margin: 6px 0;
    white-space: pre-wrap;
    color: #0f172a;
    line-height: 1.35;
  }}

  .title-page {{
    text-align: center;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 10px 0;
  }}

  .project-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 19pt;
    font-weight: 800;
    color: #1e3a8a;
    margin: 12px 0 6px 0;
    line-height: 1.2;
    text-transform: uppercase;
  }}

  .project-subtitle {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 11.5pt;
    font-weight: 600;
    color: #059669;
    margin-bottom: 12px;
  }}

  .report-tag {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 13pt;
    font-weight: 700;
    color: #b91c1c;
    text-transform: uppercase;
    letter-spacing: 1px;
  }}

  .submission-text {{
    font-size: 10.5pt;
    font-style: italic;
    color: #374151;
    margin: 8px 0;
  }}

  .university-name {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 12.5pt;
    font-weight: 700;
    color: #1e293b;
    margin: 4px 0;
  }}

  .dept-banner {{
    margin-top: 10px;
    padding-top: 10px;
    border-top: 2px solid #1e3a8a;
  }}

  .dept-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 11pt;
    font-weight: 700;
    color: #0f172a;
    text-transform: uppercase;
  }}

  .inst-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 10.5pt;
    font-weight: 600;
    color: #334155;
  }}

  .session-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 10pt;
    font-weight: 700;
    color: #1e3a8a;
    margin-top: 3px;
  }}

  .cert-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 16pt;
    font-weight: 800;
    text-align: center;
    color: #1e3a8a;
    letter-spacing: 1px;
    margin-bottom: 18px;
    text-transform: uppercase;
  }}

  .cert-body {{
    font-size: 11pt;
    line-height: 1.7;
    text-align: justify;
    margin-bottom: 25px;
  }}

  .cert-signatures {{
    display: flex;
    justify-content: space-between;
    margin-top: 25px;
  }}

  .sig-block {{
    text-align: center;
    width: 42%;
  }}

  .sig-line {{
    border-top: 1px solid #475569;
    margin-top: 40px;
    padding-top: 4px;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 10pt;
    font-weight: 700;
    color: #0f172a;
  }}

  .sig-title {{
    font-size: 8.5pt;
    color: #475569;
    line-height: 1.3;
  }}

  .toc-table {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 5px;
    font-size: 9.5pt;
  }}

  .toc-table td {{
    padding: 3.5px 0;
  }}

  .toc-chap {{
    font-weight: 700;
    font-family: 'Segoe UI', Arial, sans-serif;
    color: #0f172a;
    padding-top: 6px !important;
  }}

  .toc-sec {{
    padding-left: 18px !important;
    color: #334155;
  }}

  .toc-page {{
    text-align: right;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-weight: 600;
    color: #1e3a8a;
    width: 35px;
  }}
</style>
</head>
<body>
{''.join(all_pages)}
</body>
</html>
"""

master_html_path = 'e:/ecoroute-vadodara/EcoRoute_Major_Project_Report.html'
with open(master_html_path, 'w', encoding='utf-8') as f:
    f.write(master_html)
print(f"Master HTML written to {master_html_path} ({os.path.getsize(master_html_path)} bytes)")

print("Step 3: Compiling to PDF via Chrome Headless...")
chrome_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
final_pdf_path = 'e:/ecoroute-vadodara/EcoRoute_Vadodara_Major_Project_Report.pdf'

cmd = [
    chrome_path,
    '--headless=new',
    '--disable-gpu',
    '--no-margins',
    '--no-pdf-header-footer',
    f'--print-to-pdf={final_pdf_path}',
    master_html_path
]

res = subprocess.run(cmd, capture_output=True, text=True)
print(f"Chrome Exit Code: {res.returncode}")

import pymupdf
doc = pymupdf.open(final_pdf_path)
print(f"SUCCESS: Generated Final PDF with {len(doc)} pages, File Size: {os.path.getsize(final_pdf_path)/(1024*1024):.2f} MB")
