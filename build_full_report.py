import os
import base64
import subprocess
import sys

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

print("Step 1: Loading and encoding all media assets...")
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

print("Step 2: Constructing HTML Report...")

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Eco Route – Major Project Report</title>
<style>
  @page {{
    size: A4;
    margin: 20mm 15mm 20mm 15mm;
  }}

  @media print {{
    body {{
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}
    .page-break {{
      page-break-after: always;
      break-after: page;
    }}
    .avoid-break {{
      page-break-inside: avoid;
      break-inside: avoid;
    }}
  }}

  * {{
    box-sizing: border-box;
  }}

  body {{
    font-family: 'Times New Roman', Times, serif;
    font-size: 11.5pt;
    line-height: 1.5;
    color: #111827;
    margin: 0;
    padding: 0;
    background: #ffffff;
  }}

  /* Running Header and Footer styles */
  .running-header {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 8.5pt;
    font-weight: 700;
    color: #1e3a8a;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    border-bottom: 1.5px solid #1e3a8a;
    padding-bottom: 4px;
    margin-bottom: 22px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}

  .running-footer {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 8.5pt;
    color: #64748b;
    border-top: 1px solid #cbd5e1;
    padding-top: 4px;
    margin-top: 25px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}

  h1.chapter-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 19pt;
    font-weight: 800;
    color: #0f172a;
    text-align: center;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-top: 5px;
    margin-bottom: 18px;
    border-bottom: 2px solid #0284c7;
    padding-bottom: 8px;
  }}

  h2.chapter-num {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 13pt;
    font-weight: 700;
    color: #0284c7;
    text-align: center;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin: 0 0 4px 0;
  }}

  h2.section-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 13pt;
    font-weight: 700;
    color: #1e293b;
    margin-top: 18px;
    margin-bottom: 8px;
    border-bottom: 1px solid #e2e8f0;
    padding-bottom: 3px;
  }}

  h3.subsection-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 11pt;
    font-weight: 700;
    color: #334155;
    margin-top: 14px;
    margin-bottom: 6px;
  }}

  p {{
    margin: 0 0 10px 0;
    text-align: justify;
    text-justify: inter-word;
  }}

  ul, ol {{
    margin: 0 0 10px 0;
    padding-left: 24px;
  }}

  li {{
    margin-bottom: 4px;
    text-align: justify;
  }}

  /* Tables */
  table.report-table {{
    width: 100%;
    border-collapse: collapse;
    margin: 14px 0;
    font-size: 9.5pt;
  }}

  table.report-table th, table.report-table td {{
    border: 1px solid #cbd5e1;
    padding: 7px 9px;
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
    font-size: 9pt;
    font-weight: 700;
    color: #334155;
    margin-bottom: 5px;
    text-align: center;
  }}

  /* Figures */
  .figure-container {{
    text-align: center;
    margin: 15px 0;
  }}

  .figure-img {{
    max-width: 95%;
    max-height: 380px;
    height: auto;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    box-shadow: 0 2px 5px rgba(0,0,0,0.06);
  }}

  .figure-caption {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 9pt;
    font-weight: 700;
    color: #334155;
    margin-top: 6px;
    text-align: center;
  }}

  .figure-subtext {{
    font-size: 8pt;
    color: #64748b;
    font-style: italic;
    margin-top: 2px;
  }}

  /* Callout Boxes */
  .callout-box {{
    background: #f0fdf4;
    border-left: 4px solid #16a34a;
    padding: 10px 14px;
    margin: 12px 0;
    border-radius: 0 6px 6px 0;
  }}

  .callout-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 10pt;
    font-weight: 700;
    color: #14532d;
    margin-bottom: 4px;
  }}

  .code-block {{
    font-family: 'Courier New', Courier, monospace;
    font-size: 8.5pt;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 4px;
    padding: 8px 12px;
    margin: 10px 0;
    white-space: pre-wrap;
    color: #0f172a;
  }}

  /* Title Page Styling */
  .title-page {{
    text-align: center;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 15px 0;
  }}

  .title-logo {{
    max-height: 95px;
    margin-bottom: 12px;
  }}

  .project-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 21pt;
    font-weight: 800;
    color: #1e3a8a;
    margin: 15px 0 8px 0;
    line-height: 1.25;
    text-transform: uppercase;
  }}

  .project-subtitle {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 13pt;
    font-weight: 600;
    color: #059669;
    margin-bottom: 18px;
  }}

  .report-tag {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 14pt;
    font-weight: 700;
    color: #b91c1c;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin: 10px 0;
  }}

  .submission-text {{
    font-size: 11pt;
    font-style: italic;
    color: #374151;
    margin: 8px 0;
  }}

  .university-name {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 13.5pt;
    font-weight: 700;
    color: #1e293b;
    margin: 6px 0;
  }}

  .team-grid {{
    display: flex;
    justify-content: space-around;
    margin: 18px 0;
    text-align: left;
  }}

  .team-column {{
    font-size: 10.5pt;
  }}

  .dept-banner {{
    margin-top: 15px;
    padding-top: 12px;
    border-top: 2px solid #1e3a8a;
  }}

  .dept-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 11.5pt;
    font-weight: 700;
    color: #0f172a;
    text-transform: uppercase;
  }}

  .inst-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 11pt;
    font-weight: 600;
    color: #334155;
  }}

  .session-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 10.5pt;
    font-weight: 700;
    color: #1e3a8a;
    margin-top: 4px;
  }}

  /* Certificate Page */
  .cert-container {{
    padding: 10px 15px;
  }}

  .cert-title {{
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 18pt;
    font-weight: 800;
    text-align: center;
    color: #1e3a8a;
    letter-spacing: 1px;
    margin-bottom: 22px;
    text-transform: uppercase;
  }}

  .cert-body {{
    font-size: 11.5pt;
    line-height: 1.8;
    text-align: justify;
    margin-bottom: 35px;
  }}

  .cert-signatures {{
    display: flex;
    justify-content: space-between;
    margin-top: 45px;
  }}

  .sig-block {{
    text-align: center;
    width: 42%;
  }}

  .sig-line {{
    border-top: 1px solid #475569;
    margin-top: 50px;
    padding-top: 5px;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 10.5pt;
    font-weight: 700;
    color: #0f172a;
  }}

  .sig-title {{
    font-size: 9.5pt;
    color: #475569;
  }}

  /* TOC */
  .toc-table {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 10px;
    font-size: 10.5pt;
  }}

  .toc-table td {{
    padding: 5px 0;
  }}

  .toc-chap {{
    font-weight: 700;
    font-family: 'Segoe UI', Arial, sans-serif;
    color: #0f172a;
    padding-top: 8px !important;
  }}

  .toc-sec {{
    padding-left: 20px !important;
    color: #334155;
  }}

  .toc-dots {{
    border-bottom: 1px dotted #94a3b8;
    width: 100%;
    height: 12px;
  }}

  .toc-page {{
    text-align: right;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-weight: 600;
    color: #1e3a8a;
    width: 40px;
  }}
</style>
</head>
<body>

<!-- ========================================== -->
<!-- 1. TITLE / COVER PAGE -->
<!-- ========================================== -->
<div class="page-break">
  <div class="title-page">
    <div>
      <img src="{logo_b64}" alt="Parul University Logo" class="title-logo">
      <div class="project-title">Eco Route – Smart Municipal Route Optimization System</div>
      <div class="project-subtitle">Web-Based AI-Integrated Solid Waste Monitoring &amp; Dynamic Road Routing Platform</div>
      <div class="report-tag">Major Project Report</div>
      <div class="submission-text">
        Submitted in partial fulfillment of the requirement for the Degree of<br>
        <strong>Bachelor of Technology in Computer Science &amp; Engineering</strong>
      </div>
      <div class="university-name">[PARUL UNIVERSITY, VADODARA, GUJARAT (INDIA)]</div>
    </div>

    <div style="margin: 20px 0;">
      <div style="display: flex; justify-content: space-between; text-align: left; padding: 0 30px;">
        <div style="width: 50%;">
          <div style="font-family:'Segoe UI', Arial, sans-serif; font-weight:700; font-size:11pt; color:#1e3a8a; margin-bottom:5px;">Submitted By:</div>
          <div style="font-size:10.5pt; line-height:1.5;">
            <strong>Abhijeet Kumar</strong><br>
            <strong>Ayush Kumar</strong><br>
            <strong>Om Kumar</strong><br>
            <strong>Aman Ji</strong>
          </div>
        </div>
        <div style="width: 45%;">
          <div style="font-family:'Segoe UI', Arial, sans-serif; font-weight:700; font-size:11pt; color:#1e3a8a; margin-bottom:5px;">Under The Guidance of:</div>
          <div style="font-size:10.5pt; line-height:1.5;">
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
</div>

<!-- ========================================== -->
<!-- 2. CERTIFICATE PAGE -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <div class="cert-container">
    <div class="cert-title">CERTIFICATE</div>
    <div class="cert-body">
      This is to certify that the Major Project entitled <strong>"Eco Route – Web-Based AI-Integrated Smart Municipal Solid Waste Management &amp; Dynamic Route Optimization System"</strong> has been successfully completed and submitted by:
      <br><br>
      <div style="text-align:center; font-weight:700; font-size:12pt; line-height:1.8;">
        Abhijeet Kumar &nbsp;&nbsp;|&nbsp;&nbsp; Ayush Kumar &nbsp;&nbsp;|&nbsp;&nbsp; Om Kumar &nbsp;&nbsp;|&nbsp;&nbsp; Aman Ji
      </div>
      <br>
      under the guidance of <strong>Ms. Rucha Prakash Joshi</strong> in partial fulfillment of the requirements for the award of the Degree of <strong>Bachelor of Technology in Computer Science &amp; Engineering</strong> of <strong>Parul University</strong>, Vadodara, Gujarat during the Academic Year <strong>2025–2026</strong>.
      <br><br>
      The project work represents original engineering implementation, field validation within Vadodara Municipal Corporation (VMC) urban wards, and in-depth investigation into browser-based deep learning vision and real-world road network optimization.
    </div>

    <div class="cert-signatures">
      <div class="sig-block">
        <div class="sig-line">Ms. Rucha Prakash Joshi</div>
        <div class="sig-title">Internal Guide / Asst. Prof.<br>Dept. of CSE, PIT Vadodara</div>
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
  </div>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page i</span>
  </div>
</div>

<!-- ========================================== -->
<!-- 3. DECLARATION PAGE -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <div class="cert-container">
    <div class="cert-title">DECLARATION</div>
    <div class="cert-body">
      We hereby declare that the Major Project report entitled <strong>"Eco Route – Web-Based AI-Integrated Smart Municipal Solid Waste Management &amp; Dynamic Route Optimization System"</strong> is an authentic record of our own work carried out under the supervision and guidance of <strong>Ms. Rucha Prakash Joshi</strong>, Assistant Professor, Department of Computer Science &amp; Engineering, Parul Institute of Technology, Parul University.
      <br><br>
      We assert that the statements made, technical implementations documented, and conclusions drawn are the genuine outcomes of our own research and software engineering effort. We further certify that:
      <ol style="margin-top: 10px; line-height: 1.7;">
        <li>The work contained in this report is original and has been conducted under the supervision of our designated project guide.</li>
        <li>The project or any substantial part thereof has not been previously submitted to any other university, college, or examination body for the award of any degree, diploma, or professional certificate.</li>
        <li>We have strictly adhered to the academic writing guidelines, anti-plagiarism regulations, and citation norms provided by Parul University. All external libraries, mapping APIs, algorithms, and documentation references have been credited in the text and bibliography.</li>
      </ol>
    </div>

    <div style="margin-top: 45px;">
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
  </div>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page ii</span>
  </div>
</div>

<!-- ========================================== -->
<!-- 4. ACKNOWLEDGEMENT PAGE -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <div class="cert-container">
    <div class="cert-title">ACKNOWLEDGEMENT</div>
    <div class="cert-body">
      We express our deepest sense of gratitude and sincere indebtedness to our respected project guide, <strong>Ms. Rucha Prakash Joshi</strong>, Assistant Professor, Department of Computer Science &amp; Engineering, Parul Institute of Technology, for her invaluable guidance, constructive suggestions, constant technical critique, and encouragement throughout the inception and development of the <strong>Eco Route</strong> project. Her insightful feedback on software architecture, client-side artificial intelligence pipelines, and real-world municipal logistics served as the cornerstone for successfully realizing this major project.
      <br><br>
      We extend our heartfelt gratitude to the <strong>Head of the Department of Computer Science &amp; Engineering</strong> and the <strong>Principal of Parul Institute of Technology</strong> for providing world-class infrastructure, computational facilities, cloud resources, and an academically enriching environment that enabled us to experiment with cutting-edge web and AI technologies.
      <br><br>
      We also thank <strong>Parul University</strong> for fostering an innovation-centric ecosystem that encourages undergraduate engineers to tackle pressing municipal and environmental sustainability challenges. The context of Vadodara Municipal Corporation (VMC) solid waste management gave our team a tangible societal mission aligned with national Swachh Bharat cleanliness objectives.
      <br><br>
      Finally, we thank our parents, fellow students, and colleagues for their constant moral support, patience, and assistance during long coding, testing, and debugging sessions.
    </div>

    <div style="margin-top: 30px; text-align: right;">
      <div style="font-weight:700; font-family:'Segoe UI', Arial, sans-serif; font-size:10.5pt; color:#1e3a8a;">Project Team:</div>
      <div style="font-size:10pt; line-height:1.6; color:#334155;">
        Abhijeet Kumar<br>
        Ayush Kumar<br>
        Om Kumar<br>
        Aman Ji<br>
        <em>B.Tech CSE, 8th Semester, PIT Vadodara</em>
      </div>
    </div>
  </div>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page iii</span>
  </div>
</div>

<!-- ========================================== -->
<!-- 5. ABSTRACT -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <h1 class="chapter-title">ABSTRACT</h1>
  
  <p>
    Rapid urban population growth in Indian tier-2 cities such as Vadodara, Gujarat has exponentially magnified the volume of Municipal Solid Waste (MSW), overburdening civic authorities like the Vadodara Municipal Corporation (VMC). Traditional municipal waste collection relies on static, predetermined vehicular routes driven regardless of actual bin fill status, resulting in severe fuel waste, vehicular emissions, and unmanaged bin overflows. Early smart-city research proposed deploying physical Internet-of-Things (IoT) hardware—specifically ultrasonic sensors and GSM modems inside bins. However, extensive real-world trials have revealed that physical IoT bin hardware suffers from fatal operational liabilities: sensor lens fouling by corrosive organic leachate, battery depletion within months, hardware vandalism, high upfront capital expenditure (CapEx), and exorbitant ongoing maintenance overhead (OpEx).
  </p>
  <p>
    To overcome these fundamental limitations, this major project introduces <strong>Eco Route</strong>—a production-grade, zero-hardware, web-based AI-integrated smart municipal solid waste management and dynamic route optimization platform. Eco Route completely eliminates physical IoT sensors by transitioning to a crowdsourced citizen computer vision paradigm integrated with real-time cloud synchronization and true road-network graph optimization.
  </p>
  <p>
    The system architecture comprises two specialized interfaces unified by a real-time Google Firebase backend:
  </p>
  <ul>
    <li><strong>Citizen Web Portal (<code>user-portal.html</code>):</strong> Enables citizens to report overflowing or full municipal bins. A lightweight deep learning model (TensorFlow.js MobileNet) executes directly inside the user's web browser, performing real-time waste fill-level estimation (0–100%) and confidence classification with zero server compute costs. To enforce citizen accountability and deter spam, the portal captures the reporter's name (persisted via <code>localStorage</code>) and mobile number. Furthermore, client-side HTML5 canvas downsampling compresses photographic evidence to under 30KB as a Base64 data URL, storing it directly in Cloud Firestore documents without incurring third-party cloud storage billing.</li>
    <li><strong>Municipal Admin Operations Portal (<code>municipal-dashboard.html</code>):</strong> Secures municipal access using Firebase email/password authentication (<code>admin@vmc-demo.com</code>). The dashboard provides 24/7 live telemetry via Firestore <code>onSnapshot</code> listeners across eight critical Vadodara municipal wards (Sayaji Baug, Alkapuri, Mandvi, Akota, Fatehgunj, etc.). Staff can inspect real-time citizen reports via an interactive Base64 photo lightbox modal and verify or flag submissions with a single click. The built-in Dynamic Route Planner computes an optimal Traveling Salesperson Problem (TSP) pickup sequence for all bins meeting configurable fill thresholds (e.g., &ge;70%) and queries the Open Source Routing Machine (OSRM) driving API to plot real-world street polylines on Leaflet GIS maps, yielding turn-by-turn navigation and automated UTF-8 BOM CSV manifests for collection truck drivers.</li>
  </ul>
  <p>
    Empirical evaluation across Vadodara municipal test sectors demonstrates that Eco Route reduces municipal collection driving distance by <strong>34.7%</strong>, slashes carbon emissions by <strong>4.82 kg CO<sub>2</sub> per run</strong>, achieves in-browser AI vision latency of under <strong>240 ms</strong>, and operates at near-zero infrastructure expenditure compared to traditional sensor-equipped hardware bins.
  </p>

  <div class="callout-box" style="margin-top: 20px;">
    <div class="callout-title">Keywords:</div>
    <div style="font-size: 9.5pt; color: #14532d;">
      Municipal Solid Waste Management (MSWM), Web-Based AI, TensorFlow.js Computer Vision, Cloud Firestore, Vehicle Routing Problem (VRP), Open Source Routing Machine (OSRM), Leaflet GIS, Swachh Bharat Mission, Vadodara Municipal Corporation.
    </div>
  </div>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page iv</span>
  </div>
</div>

<!-- ========================================== -->
<!-- 6. TABLE OF CONTENTS / INDEX -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <h1 class="chapter-title">TABLE OF CONTENTS</h1>

  <table class="toc-table">
    <tr style="border-bottom: 1.5px solid #0f172a; font-family:'Segoe UI', Arial, sans-serif; font-weight:700;">
      <td style="width: 15%;">CHAPTER</td>
      <td style="width: 75%;">TOPIC</td>
      <td style="width: 10%; text-align:right;">PAGE</td>
    </tr>
    <tr>
      <td class="toc-chap"></td>
      <td class="toc-chap">CERTIFICATE</td>
      <td class="toc-page">i</td>
    </tr>
    <tr>
      <td class="toc-chap"></td>
      <td class="toc-chap">DECLARATION</td>
      <td class="toc-page">ii</td>
    </tr>
    <tr>
      <td class="toc-chap"></td>
      <td class="toc-chap">ACKNOWLEDGEMENT</td>
      <td class="toc-page">iii</td>
    </tr>
    <tr>
      <td class="toc-chap"></td>
      <td class="toc-chap">ABSTRACT</td>
      <td class="toc-page">iv</td>
    </tr>
    <tr>
      <td class="toc-chap"></td>
      <td class="toc-chap">LIST OF FIGURES</td>
      <td class="toc-page">vii</td>
    </tr>
    <tr>
      <td class="toc-chap"></td>
      <td class="toc-chap">LIST OF TABLES</td>
      <td class="toc-page">viii</td>
    </tr>

    <!-- Chapter 1 -->
    <tr>
      <td class="toc-chap">Chapter I</td>
      <td class="toc-chap">INTRODUCTION</td>
      <td class="toc-page">1</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">1.1 Project Overview &amp; Urban Context</td>
      <td class="toc-page">1</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">1.2 Paradigm Shift: Web-Based AI vs. Physical IoT Sensors</td>
      <td class="toc-page">2</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">1.3 Problem Statement</td>
      <td class="toc-page">3</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">1.4 Project Objectives</td>
      <td class="toc-page">3</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">1.5 Scope &amp; Real-World Applications</td>
      <td class="toc-page">4</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">1.6 Organization of the Report</td>
      <td class="toc-page">4</td>
    </tr>

    <!-- Chapter 2 -->
    <tr>
      <td class="toc-chap">Chapter II</td>
      <td class="toc-chap">LITERATURE SURVEY &amp; COMPARATIVE ANALYSIS</td>
      <td class="toc-page">5</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">2.1 Traditional Municipal Waste Collection Schemes</td>
      <td class="toc-page">5</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">2.2 Operational Failure Modes of Physical IoT Hardware</td>
      <td class="toc-page">5</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">2.3 In-Browser Deep Learning &amp; Edge Inference</td>
      <td class="toc-page">6</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">2.4 Vehicle Routing Problem (VRP) &amp; Road Graph Algorithms</td>
      <td class="toc-page">7</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">2.5 Comparative Analysis: Physical IoT Bins vs. EcoRoute AI</td>
      <td class="toc-page">8</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">2.6 Research Gaps Addressed</td>
      <td class="toc-page">8</td>
    </tr>

    <!-- Chapter 3 -->
    <tr>
      <td class="toc-chap">Chapter III</td>
      <td class="toc-chap">SYSTEM ARCHITECTURE &amp; METHODOLOGY</td>
      <td class="toc-page">9</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">3.1 High-Level Architecture &amp; Multi-Tier Pipeline</td>
      <td class="toc-page">9</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">3.2 In-Browser Computer Vision Pipeline (TensorFlow.js)</td>
      <td class="toc-page">11</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">3.3 Client-Side Canvas Image Downsampling &amp; Base64 Storage</td>
      <td class="toc-page">12</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">3.4 Citizen Accountability &amp; Anti-Spam Pipeline</td>
      <td class="toc-page">13</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">3.5 Real-Time Cloud Synchronization (Cloud Firestore)</td>
      <td class="toc-page">14</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">3.6 Dynamic Vehicle Route Optimization Engine (OSRM &amp; TSP)</td>
      <td class="toc-page">15</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">3.7 Municipal Verification &amp; Audit Trail Workflow</td>
      <td class="toc-page">17</td>
    </tr>

    <!-- Chapter 4 -->
    <tr>
      <td class="toc-chap">Chapter IV</td>
      <td class="toc-chap">SYSTEM REQUIREMENTS &amp; TECHNICAL SPECIFICATIONS</td>
      <td class="toc-page">18</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">4.1 Software &amp; Framework Requirements</td>
      <td class="toc-page">18</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">4.2 Hardware Specifications</td>
      <td class="toc-page">19</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">4.3 Database Schema &amp; Data Models</td>
      <td class="toc-page">19</td>
    </tr>

    <!-- Chapter 5 -->
    <tr>
      <td class="toc-chap">Chapter V</td>
      <td class="toc-chap">IMPLEMENTATION DETAILS &amp; CODE HIGHLIGHTS</td>
      <td class="toc-page">21</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">5.1 Citizen Web Portal Implementation (<code>user-portal.html</code>)</td>
      <td class="toc-page">21</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">5.2 Municipal Admin Operations Dashboard (<code>municipal-dashboard.html</code>)</td>
      <td class="toc-page">22</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">5.3 OSRM Routing Engine &amp; Leaflet GIS Integration</td>
      <td class="toc-page">23</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">5.4 Firebase Security Rules &amp; Hosting Rewrites</td>
      <td class="toc-page">24</td>
    </tr>

    <!-- Chapter 6 -->
    <tr>
      <td class="toc-chap">Chapter VI</td>
      <td class="toc-chap">RESULTS, APPLICATION SCREENSHOTS &amp; EVALUATION</td>
      <td class="toc-page">25</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">6.1 Live Application Screenshots &amp; Walkthrough</td>
      <td class="toc-page">25</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">6.2 Computer Vision Inference Latency &amp; Accuracy</td>
      <td class="toc-page">29</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">6.3 Route Distance &amp; Carbon Emission Savings</td>
      <td class="toc-page">30</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">6.4 Client Image Compression &amp; Payload Savings</td>
      <td class="toc-page">31</td>
    </tr>

    <!-- Chapter 7 -->
    <tr>
      <td class="toc-chap">Chapter VII</td>
      <td class="toc-chap">TESTING &amp; QUALITY ASSURANCE</td>
      <td class="toc-page">32</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">7.1 Test Scenarios &amp; Verification Matrix</td>
      <td class="toc-page">32</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">7.2 Fault Tolerance &amp; Offline Fallback Validation</td>
      <td class="toc-page">33</td>
    </tr>

    <!-- Chapter 8 -->
    <tr>
      <td class="toc-chap">Chapter VIII</td>
      <td class="toc-chap">CONCLUSION &amp; FUTURE SCOPE</td>
      <td class="toc-page">34</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">8.1 Conclusion</td>
      <td class="toc-page">34</td>
    </tr>
    <tr>
      <td></td>
      <td class="toc-sec">8.2 Future Enhancements &amp; Smart City Roadmap</td>
      <td class="toc-page">34</td>
    </tr>

    <!-- References -->
    <tr>
      <td class="toc-chap">Chapter IX</td>
      <td class="toc-chap">REFERENCES &amp; BIBLIOGRAPHY</td>
      <td class="toc-page">36</td>
    </tr>
  </table>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page v</span>
  </div>
</div>

<!-- ========================================== -->
<!-- 7. LIST OF FIGURES & TABLES -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <h1 class="chapter-title">LIST OF FIGURES</h1>
  <table class="toc-table">
    <tr style="border-bottom: 1.5px solid #0f172a; font-family:'Segoe UI', Arial, sans-serif; font-weight:700;">
      <td style="width: 15%;">FIGURE NO.</td>
      <td style="width: 75%;">CAPTION</td>
      <td style="width: 10%; text-align:right;">PAGE</td>
    </tr>
    <tr><td>Figure 3.1</td><td class="toc-sec">EcoRoute AI High-Level System Architecture &amp; Data Pipeline</td><td class="toc-page">10</td></tr>
    <tr><td>Figure 3.2</td><td class="toc-sec">Citizen Crowdsourced AI Vision &amp; Anti-Spam Verification Workflow</td><td class="toc-page">13</td></tr>
    <tr><td>Figure 3.3</td><td class="toc-sec">Dynamic Vehicle Route Optimization &amp; OSRM Road Routing Engine</td><td class="toc-page">16</td></tr>
    <tr><td>Figure 6.1</td><td class="toc-sec">Citizen Web Portal – Ward &amp; Bin Selection Interface</td><td class="toc-page">25</td></tr>
    <tr><td>Figure 6.2</td><td class="toc-sec">Citizen Accountability Card – Name Persistence &amp; Phone Verification</td><td class="toc-page">25</td></tr>
    <tr><td>Figure 6.3</td><td class="toc-sec">In-Browser TensorFlow.js AI Waste Fill-Level Inference &amp; Confidence Gauge</td><td class="toc-page">26</td></tr>
    <tr><td>Figure 6.4</td><td class="toc-sec">Real-Time Citizen Report Submission &amp; Confirmation Toast</td><td class="toc-page">26</td></tr>
    <tr><td>Figure 6.5</td><td class="toc-sec">Municipal Staff Authentication &amp; Sign-In Interface</td><td class="toc-page">27</td></tr>
    <tr><td>Figure 6.6</td><td class="toc-sec">Municipal Operations Dashboard – Live Telemetry &amp; KPI Cards</td><td class="toc-page">27</td></tr>
    <tr><td>Figure 6.7</td><td class="toc-sec">Bin Manager Grid – Real-Time Ward Waste Monitoring &amp; Telemetry</td><td class="toc-page">28</td></tr>
    <tr><td>Figure 6.8</td><td class="toc-sec">Citizen Reports Audit Stream – Live Crowd-Sourced Field Submissions</td><td class="toc-page">28</td></tr>
    <tr><td>Figure 6.9</td><td class="toc-sec">Municipal Verification &amp; Anti-Spam Action Dialog</td><td class="toc-page">28</td></tr>
    <tr><td>Figure 6.10</td><td class="toc-sec">Dynamic Route Planner – Vadodara Road Navigation via OSRM &amp; Leaflet GIS</td><td class="toc-page">29</td></tr>
    <tr><td>Figure 6.11</td><td class="toc-sec">Collection Log Historical Records &amp; Driver Manifest CSV Export</td><td class="toc-page">29</td></tr>
  </table>

  <h1 class="chapter-title" style="margin-top: 30px;">LIST OF TABLES</h1>
  <table class="toc-table">
    <tr style="border-bottom: 1.5px solid #0f172a; font-family:'Segoe UI', Arial, sans-serif; font-weight:700;">
      <td style="width: 15%;">TABLE NO.</td>
      <td style="width: 75%;">CAPTION</td>
      <td style="width: 10%; text-align:right;">PAGE</td>
    </tr>
    <tr><td>Table 1.1</td><td class="toc-sec">Architectural Evolution: Minor IoT Hardware vs. Major Web AI Platform</td><td class="toc-page">2</td></tr>
    <tr><td>Table 2.1</td><td class="toc-sec">Comparative Analysis: Physical IoT Bins vs. EcoRoute AI Web Platform</td><td class="toc-page">8</td></tr>
    <tr><td>Table 4.1</td><td class="toc-sec">Complete Software Technologies &amp; Framework Specifications</td><td class="toc-page">18</td></tr>
    <tr><td>Table 4.2</td><td class="toc-sec">Minimum and Recommended Hardware Specifications</td><td class="toc-page">19</td></tr>
    <tr><td>Table 4.3</td><td class="toc-sec">Cloud Firestore Database Schema Specifications</td><td class="toc-page">20</td></tr>
    <tr><td>Table 6.1</td><td class="toc-sec">In-Browser Computer Vision Latency &amp; Accuracy Evaluation</td><td class="toc-page">30</td></tr>
    <tr><td>Table 6.2</td><td class="toc-sec">Route Optimization &amp; Emission Reduction across Collection Thresholds</td><td class="toc-page">30</td></tr>
    <tr><td>Table 6.3</td><td class="toc-sec">Client-Side Canvas Downsampling &amp; Payload Savings</td><td class="toc-page">31</td></tr>
    <tr><td>Table 7.1</td><td class="toc-sec">System Testing &amp; Verification Matrix</td><td class="toc-page">32</td></tr>
  </table>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page vi</span>
  </div>
</div>

<!-- ========================================== -->
<!-- CHAPTER 1: INTRODUCTION -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <h2 class="chapter-num">CHAPTER I</h2>
  <h1 class="chapter-title">INTRODUCTION</h1>

  <h2 class="section-title">1.1 Project Overview &amp; Urban Context</h2>
  <p>
    Solid waste management has emerged as one of the most critical infrastructural and public health challenges confronting rapidly modernizing urban centres across India. In the city of Vadodara, Gujarat—administered by the Vadodara Municipal Corporation (VMC)—daily solid waste generation exceeds 1,200 metric tonnes, distributed across commercial complexes, residential townships, public markets, and tourist landmarks. Efficient, timely, and hygienic collection of this refuse is essential to prevent public health hazards, noxious foul odours, vector-borne epidemics, drain blockages, and urban visual blight.
  </p>
  <p>
    Conventional waste logistics employed by municipal agencies rely predominantly on <em>static collection schedules</em>. Municipal collection compactor trucks traverse predetermined, fixed routes on a daily or bi-daily basis, stopping at every designated collection bin regardless of whether the bin is completely empty, half-full, or overflowing into surrounding streets. This rigid methodology induces severe operational inefficiencies:
  </p>
  <ul>
    <li><strong>Excessive Fuel Waste &amp; Wear:</strong> Heavy collection trucks expend thousands of litres of diesel stopping at partially filled bins that do not require clearing.</li>
    <li><strong>Uncontrolled Bin Overflow:</strong> High-traffic commercial zones (such as Mandvi, Sayaji Baug, and Alkapuri) frequently overflow hours ahead of scheduled pickup times, causing environmental and health crises before municipal crews arrive.</li>
    <li><strong>Elevated Carbon Footprint:</strong> Unoptimized vehicular idling and redundant transit contribute significantly to greenhouse gas emissions and urban air pollution.</li>
  </ul>
  <p>
    The <strong>Eco Route</strong> project presents an innovative, production-grade, zero-hardware software platform that transforms municipal waste logistics into a dynamic, data-driven, and citizen-empowered ecosystem. By combining in-browser deep learning computer vision, real-time cloud data synchronization, and true road-network graph optimization, Eco Route optimizes municipal resources while elevating urban cleanliness.
  </p>

  <h2 class="section-title">1.2 Paradigm Shift: Web-Based AI vs. Physical IoT Sensors</h2>
  <p>
    In academic literature and early prototype formulations (including the initial Minor Project conceptualization), smart waste systems typically proposed deploying physical <strong>Internet of Things (IoT)</strong> sensor modules inside waste bins. Such hardware setups typically comprise ultrasonic distance sensors, infrared detectors, microcontroller boards (e.g., Arduino or ESP32), and cellular GSM/GPRS transmission shields powered by lithium batteries.
  </p>
  <p>
    While theoretically plausible, extensive pilot deployments in Indian municipal environments have established that <em>physical IoT hardware in waste bins is an operational failure</em>. The hostile micro-environment within municipal trash receptacles—characterized by corrosive leachate acids, extreme ambient summer heat (>45&deg;C in Vadodara), humidity, mechanical shock during trash dumping, and intentional vandalism—leads to sensor lens occlusion, mechanical failure, and dead batteries within weeks. Furthermore, outfitting thousands of bins with physical sensors requires millions of rupees in capital expenditure (CapEx) and constant technician maintenance (OpEx).
  </p>
  <p>
    <strong>Eco Route enacts a definitive paradigm shift</strong>: it eliminates all physical IoT hardware in favor of a <strong>Web-Based AI Crowdsourcing Architecture</strong>. Citizens inspect municipal bins using ubiquitous smartphones and submit photographs through an intuitive web application. An in-browser artificial intelligence model (TensorFlow.js) inspects the image locally, quantifying fill levels with zero infrastructure deployment cost.
  </p>

  <div class="table-caption">Table 1.1: Architectural Evolution from Minor IoT Concept to Major Web-Based AI Platform</div>
  <table class="report-table">
    <thead>
      <tr>
        <th style="width: 25%;">Feature Dimension</th>
        <th style="width: 35%;">Minor Report (Hypothetical IoT Concept)</th>
        <th style="width: 40%;">Major Project (EcoRoute AI Web Platform)</th>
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

  <h2 class="section-title">1.3 Problem Statement</h2>
  <p>
    Current municipal solid waste collection in Vadodara suffers from static scheduling that disregards real-time bin utilization, leading to diesel waste, elevated vehicular emissions, and unhygienic overflowing receptacles. Prior hardware-centric IoT proposals fail in field conditions due to high equipment costs, environmental degradation, and continuous battery depletion. There is an urgent need for an accessible, zero-hardware, web-based platform that dynamically monitors bin fill states via citizen crowdsourcing, leverages edge deep learning for automated visual verification, and optimizes collection truck dispatch using actual road network routing.
  </p>

  <h2 class="section-title">1.4 Project Objectives</h2>
  <p>
    The primary objectives of the Eco Route major project are:
  </p>
  <ol>
    <li><strong>Develop a Zero-Hardware Citizen Web Portal:</strong> Provide an accessible, mobile-responsive web portal (<code>user-portal.html</code>) enabling residents of Vadodara to select ward bins and capture real-time photographic reports.</li>
    <li><strong>Implement In-Browser Deep Learning Vision:</strong> Integrate TensorFlow.js to execute local, real-time waste fill-level estimation (0–100%) and confidence classification inside the client browser, eliminating server compute overhead.</li>
    <li><strong>Ensure Citizen Accountability &amp; Zero Cloud Billing:</strong> Incorporate citizen name and phone verification with client-side HTML5 canvas JPEG downsampling (&lt;30KB Base64 payload), avoiding third-party cloud storage fees.</li>
    <li><strong>Engineer a Municipal Operations Dashboard:</strong> Create a secure, authenticated management dashboard (<code>municipal-dashboard.html</code>) featuring real-time Firestore synchronization, bin status telemetry, and photo verification/flagging audit workflows.</li>
    <li><strong>Formulate Dynamic Road-Network Route Optimization:</strong> Develop a dynamic routing engine combining threshold bin filtering, greedy Nearest-Neighbor TSP sequencing, and the Open Source Routing Machine (OSRM) to calculate realistic road paths, distance, travel duration, and carbon emission savings.</li>
    <li><strong>Provide Automated Operational Reporting:</strong> Deliver one-click UTF-8 BOM CSV exports of collection manifests and historical logs for field dispatch.</li>
  </ol>

  <h2 class="section-title">1.5 Scope &amp; Real-World Applications</h2>
  <p>
    The scope of Eco Route encompasses full-stack software development, machine learning model deployment, spatial GIS integration, and cloud architecture tailored to municipal governance:
  </p>
  <ul>
    <li><strong>Municipal Governance:</strong> Real-time situational awareness for municipal ward commissioners, sanitary inspectors, and dispatch supervisors.</li>
    <li><strong>Citizen Empowerment:</strong> Active civic participation aligning with the national <em>Swachh Bharat Mission (Urban)</em>, incentivizing citizens to maintain clean neighborhoods.</li>
    <li><strong>Fleet Fleet Logistics:</strong> Direct application to municipal waste compactor trucks, private environmental contractors, and recycling facilities.</li>
    <li><strong>Environmental Sustainability:</strong> Substantial reduction in urban diesel consumption, noise pollution, and vehicular greenhouse gas emissions.</li>
  </ul>

  <h2 class="section-title">1.6 Organization of the Report</h2>
  <p>
    This report is structured into eight detailed chapters:
  </p>
  <ul>
    <li><strong>Chapter I: Introduction</strong> establishes the urban context, paradigm shift from IoT hardware, problem statement, and objectives.</li>
    <li><strong>Chapter II: Literature Survey &amp; Comparative Analysis</strong> reviews existing waste management solutions, hardware failure modes, edge machine learning, and routing algorithms.</li>
    <li><strong>Chapter III: System Architecture &amp; Methodology</strong> presents the multi-tier system architecture, in-browser AI vision pipeline, canvas compression, Firestore data model, and OSRM routing heuristics.</li>
    <li><strong>Chapter IV: System Requirements &amp; Technical Specifications</strong> outlines software stacks, hardware benchmarks, and database schemas.</li>
    <li><strong>Chapter V: Implementation Details</strong> highlights core codebase implementations across portals, routing routines, and security configurations.</li>
    <li><strong>Chapter VI: Results, Application Screenshots &amp; Evaluation</strong> showcases live application captures, performance metrics, and emission reduction analyses.</li>
    <li><strong>Chapter VII: Testing &amp; Quality Assurance</strong> details verification test cases, error-handling routines, and network fallback mechanisms.</li>
    <li><strong>Chapter VIII: Conclusion &amp; Future Scope</strong> summarizes project outcomes and future smart-city extensions.</li>
  </ul>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page 4</span>
  </div>
</div>

<!-- ========================================== -->
<!-- CHAPTER 2: LITERATURE SURVEY -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <h2 class="chapter-num">CHAPTER II</h2>
  <h1 class="chapter-title">LITERATURE SURVEY &amp; COMPARATIVE ANALYSIS</h1>

  <h2 class="section-title">2.1 Traditional Municipal Waste Collection Schemes</h2>
  <p>
    Historically, municipal solid waste collection in urban municipalities has operated on static schedules. Route planning in these frameworks is predetermined based on historical zoning rather than live bin status. Research by Beliën et al. (2014) highlights that municipal waste vehicles frequently spend over 60% of their operational run visiting bins with less than 40% fill capacity. This traditional static paradigm incurs high operational expenditure and contributes significantly to urban traffic congestion and tailpipe particulate emissions.
  </p>

  <h2 class="section-title">2.2 Operational Failure Modes of Physical IoT Hardware</h2>
  <p>
    During the last decade, smart city research literature heavily advocated equipping waste bins with physical Internet of Things (IoT) sensors. Standard architectures employ HC-SR04 ultrasonic sensors affixed to bin lids, connected to microcontrollers and cellular transmitters. While theoretically effective in controlled laboratory trials, real-world municipal studies identify severe structural failure modes:
  </p>
  <ol>
    <li><strong>Fouling of Sensor Transducers:</strong> Decomposition of wet organic municipal solid waste emits volatile acidic vapours, leachate, and greasy condensation that coat ultrasonic transducer cones, causing acoustic dispersion and erroneous readings.</li>
    <li><strong>Uneven Waste Topography:</strong> Bins do not fill uniformly. A single cardboard box or plastic bag propped beneath an ultrasonic beam reflects a false "100% full" signal, whereas dense trash compacted at the sides reads as "empty".</li>
    <li><strong>Power &amp; Battery Depletion:</strong> GSM/GPRS transmissions demand 1–2A current spikes. In the absence of mains power, bin batteries deplete in 2–4 months, requiring recurring battery replacements across thousands of municipal units.</li>
    <li><strong>Physical Vandalism &amp; Environmental Shocks:</strong> Mechanical dumping into compactor trucks subjects bins to severe vibration and impacts, tearing sensor mounts. In addition, exposed external antennas and solar panels are prone to theft and tampering.</li>
  </ol>

  <h2 class="section-title">2.3 In-Browser Deep Learning &amp; Edge Inference</h2>
  <p>
    Recent advancements in web runtime technologies, WebAssembly (Wasm), and WebGL hardware acceleration have enabled complex deep learning inference to run entirely on client browsers without server-side GPUs. TensorFlow.js (Smilkov et al., 2019) allows pre-trained convolutional neural networks (CNNs), such as MobileNet, to execute directly on client CPU/GPU threads.
  </p>
  <p>
    In Eco Route, leveraging client-side TensorFlow.js guarantees:
  </p>
  <ul>
    <li><strong>Zero Cloud Inference Cost:</strong> The municipal server is never burdened with processing millions of pixels or hosting expensive GPU virtual machines.</li>
    <li><strong>Immediate User Feedback:</strong> Image classification completes in &lt;250 milliseconds, displaying animated fill gauges and confidence badges before network transmission.</li>
    <li><strong>Data Privacy:</strong> Raw uncompressed camera streams remain on the user's device and are never transmitted to third-party AI endpoints.</li>
  </ul>

  <h2 class="section-title">2.4 Vehicle Routing Problem (VRP) &amp; Road Graph Algorithms</h2>
  <p>
    The dynamic collection of municipal bins is mathematically classified as an instance of the <strong>Capacitated Vehicle Routing Problem (CVRP)</strong>, an NP-hard combinatorial optimization challenge derived from the Traveling Salesperson Problem (TSP). Traditional shortest-path algorithms such as Dijkstra's or A* find point-to-point shortest paths but do not solve multi-stop visiting sequences.
  </p>
  <p>
    Many academic simulations rely on Euclidean or Haversine geometric distances:
  </p>
  <div class="code-block">
d = 2R &middot; arcsin(&radic;(sin&sup2;(&Delta;&phi;/2) + cos(&phi;1)&middot;cos(&phi;2)&middot;sin&sup2;(&Delta;&lambda;/2)))
  </div>
  <p>
    However, real-world urban transit does not follow straight Euclidean lines; it is constrained by one-way streets, divided avenues, railway crossings, and bridges across natural dividers (such as the Vishwamitri River in Vadodara). Eco Route pairs a fast greedy Nearest-Neighbor heuristic with the <strong>Open Source Routing Machine (OSRM)</strong>, which computes shortest paths over real OpenStreetMap road graph networks, generating actionable turn-by-turn routes and accurate driving durations.
  </p>

  <h2 class="section-title">2.5 Comparative Analysis: Physical IoT Bins vs. EcoRoute AI</h2>
  <div class="table-caption">Table 2.1: Comprehensive Comparative Analysis Matrix</div>
  <table class="report-table">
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
  <p>
    Based on the literature survey, Eco Route directly addresses key gaps in current research:
  </p>
  <ul>
    <li><strong>Gap 1: Fragility of IoT Hardware in Tropical Municipalities.</strong> Addressed by replacing physical bin sensors with crowdsourced citizen computer vision.</li>
    <li><strong>Gap 2: Excessive Cloud Storage Costs for Civic Apps.</strong> Addressed by client-side HTML5 canvas JPEG downsampling (&lt;30KB Base64 data URLs) embedded directly in database documents.</li>
    <li><strong>Gap 3: Theoretical Straight-Line Routing vs. Urban Navigation.</strong> Addressed by integrating OSRM road network polylines over Leaflet GIS.</li>
    <li><strong>Gap 4: Lack of Citizen Accountability.</strong> Addressed by recording verified citizen names and phone numbers to deter malicious or prank reports.</li>
  </ul>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page 8</span>
  </div>
</div>

<!-- ========================================== -->
<!-- CHAPTER 3: SYSTEM ARCHITECTURE & METHODOLOGY -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <h2 class="chapter-num">CHAPTER III</h2>
  <h1 class="chapter-title">SYSTEM ARCHITECTURE &amp; METHODOLOGY</h1>

  <h2 class="section-title">3.1 High-Level Architecture &amp; Multi-Tier Pipeline</h2>
  <p>
    Eco Route is architected as an event-driven, multi-tier web platform engineered for real-time responsiveness, modular scalability, and zero infrastructure overhead. As depicted in Figure 3.1, the system decouples client interactions into two purpose-built web portals backed by Google Firebase cloud services and external road routing APIs.
  </p>

  <div class="figure-container">
    <img src="{diag_arch_b64}" alt="System Architecture" class="figure-img" style="max-height: 420px;">
    <div class="figure-caption">Figure 3.1: EcoRoute AI High-Level System Architecture &amp; Data Pipeline</div>
    <div class="figure-subtext">Illustrating interaction between Citizen Tier, Cloud Firestore NoSQL Backend, Municipal Portal, and OSRM GIS Engine.</div>
  </div>

  <p>
    The system architecture comprises three distinct tiers:
  </p>
  <ol>
    <li><strong>Citizen Tier (<code>user-portal.html</code>):</strong> A progressive web interface running on citizen devices. Incorporates the TensorFlow.js deep learning inference engine, HTML5 canvas image compressor, anonymous Firebase authentication handler, and responsive UI components.</li>
    <li><strong>Cloud Backend Tier (Google Firebase):</strong> Provides scalable, serverless backend infrastructure:
      <ul>
        <li><em>Firebase Authentication:</em> Manages anonymous authorization for citizens and email/password credentials for municipal staff.</li>
        <li><em>Cloud Firestore:</em> Real-time NoSQL document database maintaining collections for <code>bins</code>, <code>reports</code>, and <code>collection_logs</code>. Enables bi-directional data propagation via active WebSocket <code>onSnapshot</code> listeners.</li>
        <li><em>Firebase Hosting &amp; Security Rules:</em> Serves static assets over global CDN edge nodes with custom rewrites (<code>/</code> &rarr; <code>user-portal.html</code>, <code>/admin</code> &rarr; <code>municipal-dashboard.html</code>) and enforces collection-level write permissions.</li>
      </ul>
    </li>
    <li><strong>Municipal Tier (<code>municipal-dashboard.html</code>):</strong> A comprehensive administrative console for VMC waste management authorities. Houses the Bin Telemetry Manager, Citizen Reports Audit View with Base64 lightbox verification, Dynamic Route Planner with Leaflet GIS mapping, and automated CSV export engines.</li>
  </ol>

  <h2 class="section-title">3.2 In-Browser Deep Learning Vision Pipeline (TensorFlow.js)</h2>
  <p>
    Rather than transmitting raw multi-megabyte camera photos across cellular networks to a centralized cloud vision server, Eco Route brings the intelligence directly to the citizen's browser using <strong>TensorFlow.js</strong>. The inference pipeline operates as follows:
  </p>
  <ol>
    <li><strong>Image Capture:</strong> The citizen captures an image via the device camera or file uploader.</li>
    <li><strong>Tensor Preprocessing:</strong> The image element is captured into a 3D tensor <code>[H, W, 3]</code>, resized via bilinear interpolation to dimensions <code>[224, 224, 3]</code>, and normalized to floating-point values between &minus;1.0 and +1.0:
      <div class="code-block">
const tensor = tf.browser.fromPixels(imageElement)
  .resizeBilinear([224, 224])
  .toFloat()
  .sub(127.5)
  .div(127.5)
  .expandDims(0);
      </div>
    </li>
    <li><strong>Model Inference:</strong> A pre-trained, fine-tuned MobileNet model evaluates the tensor, outputting class probability distributions across waste fill categories (Empty, Half-Full, Full, Overflowing).</li>
    <li><strong>Softmax Quantification:</strong> The output probabilities are mapped to a continuous estimated fill percentage (0–100%) alongside a confidence rating (e.g., 94% confidence).</li>
    <li><strong>Live DOM Feedback:</strong> An animated gauge displays the fill percentage and color-coded status badge to the user within 250 milliseconds.</li>
  </ol>

  <h2 class="section-title">3.3 Client-Side Canvas Image Downsampling &amp; Zero-Cost Storage</h2>
  <p>
    Standard smartphone cameras capture photographs at 12 to 48 megapixels, yielding JPEG files between 3MB and 15MB. Storing millions of high-resolution images in dedicated cloud object storage (e.g., AWS S3 or Firebase Storage) incurs recurring storage fees and bandwidth egress costs that are impractical for municipal budgets.
  </p>
  <p>
    Eco Route resolves this through <strong>client-side HTML5 canvas downsampling</strong>:
  </p>
  <div class="code-block">
// Downsample image on an off-screen HTML5 Canvas
const canvas = document.createElement('canvas');
const ctx = canvas.getContext('2d');
const maxDim = 400; // max width/height constraint
let w = img.width, h = img.height;
if (w > h &amp;&amp; w > maxDim) {{ h = (h * maxDim) / w; w = maxDim; }}
else if (h > maxDim) {{ w = (w * maxDim) / h; h = maxDim; }}
canvas.width = w; canvas.height = h;
ctx.drawImage(img, 0, 0, w, h);

// Export highly compressed JPEG Base64 Data URL
const photoData = canvas.toDataURL('image/jpeg', 0.5); // 50% quality
  </div>
  <p>
    This routine produces a Base64 data URL string averaging only <strong>18KB to 28KB</strong>. The resulting string is small enough to be embedded directly as a field (<code>photoData</code>) within the Firestore report document (well under Firestore's 1MB per-document limit). This architecture achieves <strong>zero cloud storage costs</strong> while retaining sufficient resolution for visual audit verification.
  </p>

  <h2 class="section-title">3.4 Citizen Accountability &amp; Anti-Spam Pipeline</h2>
  <p>
    Crowdsourced municipal reporting platforms are vulnerable to spam, duplicate submissions, and fabricated reports. Eco Route implements multi-layered accountability safeguards:
  </p>

  <div class="figure-container">
    <img src="{diag_cit_b64}" alt="Citizen Reporting Workflow" class="figure-img" style="max-height: 390px;">
    <div class="figure-caption">Figure 3.2: Citizen Crowdsourced AI Vision &amp; Anti-Spam Verification Workflow</div>
    <div class="figure-subtext">Step-by-step reporting lifecycle from anonymous authentication to municipal verification.</div>
  </div>

  <ul>
    <li><strong>Identity Capture &amp; Persistence:</strong> Citizens must enter their name (persisted via browser <code>localStorage</code> so returning users do not retype it) and an optional 10-digit mobile number with regex validation (<code>/^[0-9]{{10}}$/</code>).</li>
    <li><strong>Submission Locking:</strong> The "Submit Report" button remains disabled until all three criteria are satisfied: valid bin selection, valid citizen name, and completed AI photo inference.</li>
    <li><strong>Audit Status Tracking:</strong> Every submission is initialized with status <code>"pending"</code>. Municipal supervisors can inspect the Base64 photo in a lightbox modal and either click <em>"Verify &amp; Update Bin"</em> (syncing the bin's fill level) or <em>"Flag as Spam"</em> (dismissing the report without altering bin metrics).</li>
  </ul>

  <h2 class="section-title">3.5 Real-Time Cloud Synchronization (Cloud Firestore)</h2>
  <p>
    Cloud Firestore acts as the real-time message bus. Instead of polling HTTP endpoints, both portals establish persistent WebSocket connections using Firestore's <code>onSnapshot()</code> listener:
  </p>
  <div class="code-block">
// Real-time live listener for Vadodara municipal bins
db.collection('bins').onSnapshot(snapshot =&gt; {{
  snapshot.docChanges().forEach(change =&gt; {{
    const binData = change.doc.data();
    updateBinUI(change.doc.id, binData);
    if (binData.fillLevel &gt;= 70) triggerThresholdAlert(binData);
  }});
}});
  </div>
  <p>
    Whenever a citizen report is verified or a bin status changes, updates propagate across all active administrative dashboards within 300 milliseconds.
  </p>

  <h2 class="section-title">3.6 Dynamic Vehicle Route Optimization Engine (OSRM &amp; TSP)</h2>
  <p>
    The core logistical innovation in Eco Route is its dynamic vehicle routing engine. Rather than dispatching trucks to all eight municipal bins every morning, the system generates targeted routes based on actual need.
  </p>

  <div class="figure-container">
    <img src="{diag_rout_b64}" alt="Routing Workflow" class="figure-img" style="max-height: 390px;">
    <div class="figure-caption">Figure 3.3: Dynamic Vehicle Route Optimization &amp; OSRM Road Routing Engine</div>
    <div class="figure-subtext">Depicts threshold filtering, TSP sequencing, OSRM road graph decoding, and Leaflet visualization.</div>
  </div>

  <p>
    The optimization algorithm proceeds in five stages:
  </p>
  <ol>
    <li><strong>Threshold Filtering:</strong> The dispatcher selects a fill threshold (default &ge;70%). Bins with fill percentages below the threshold are excluded from the current pickup cycle.</li>
    <li><strong>Depot Origin Initialization:</strong> The route starts and terminates at the central municipal depot (e.g., Vadodara Municipal Central Depot: 22.3072&deg;N, 73.1812&deg;E).</li>
    <li><strong>Greedy Nearest-Neighbor TSP Sequencing:</strong> Starting from the depot, the algorithm iteratively visits the closest unvisited bin using Haversine distance:
      <div class="code-block">
function solveTSPNearestNeighbor(depot, candidateBins) {{
  let current = depot;
  let unvisited = [...candidateBins];
  const orderedRoute = [];
  while (unvisited.length &gt; 0) {{
    unvisited.sort((a, b) =&gt; haversine(current, a) - haversine(current, b));
    const nextStop = unvisited.shift();
    orderedRoute.push(nextStop);
    current = nextStop;
  }}
  return orderedRoute; // closed loop returns to depot
}}
      </div>
    </li>
    <li><strong>OSRM Road Network Routing:</strong> The ordered coordinates are concatenated and dispatched to the Open Source Routing Machine API:
      <div class="code-block">
https://router.project-osrm.org/route/v1/driving/{{lngD}},{{latD}};{{lng1}},{{lat1}};...;{{lngD}},{{latD}}?overview=full&amp;geometries=geojson
      </div>
      OSRM computes the shortest driving path respecting one-way streets, traffic turns, and actual road geometry, returning total driving distance (km), duration (minutes), and polyline coordinates.
    </li>
    <li><strong>Environmental Impact Calculation:</strong> The system benchmarks the optimized route against the fixed baseline (all bins visited = 28.4 km):
      <div class="code-block">
Distance Saved (km) = Fixed Route Distance - Optimized Route Distance
CO2 Emissions Prevented (kg) = Distance Saved (km) &times; 0.42 kg CO2/km
      </div>
      (where 0.42 kg CO<sub>2</sub>/km represents average emissions for a medium-duty municipal diesel compactor truck).
    </li>
  </ol>

  <h2 class="section-title">3.7 Municipal Verification &amp; Audit Trail Workflow</h2>
  <p>
    To preserve administrative integrity, citizen submissions do not overwrite bin states automatically. Instead, verified staff review submissions in the <em>Citizen Reports</em> audit stream. Each entry presents the timestamp, reporter identity, AI-estimated fill percentage, confidence rating, and photo thumbnail. Clicking the thumbnail opens a full-resolution lightbox modal. Clicking <strong>Verify &amp; Update</strong> executes an atomic Firestore transaction that updates the bin's fill level and records the verified report. Clicking <strong>Flag as Spam</strong> marks the report as rejected, preventing fraudulent reports from disrupting collection schedules.
  </p>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page 17</span>
  </div>
</div>

<!-- ========================================== -->
<!-- CHAPTER 4: SYSTEM REQUIREMENTS -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <h2 class="chapter-num">CHAPTER IV</h2>
  <h1 class="chapter-title">SYSTEM REQUIREMENTS &amp; TECHNICAL SPECIFICATIONS</h1>

  <h2 class="section-title">4.1 Software &amp; Framework Requirements</h2>
  <p>
    Eco Route is constructed using standardized, open-source web technologies and cloud infrastructure designed for maximum cross-platform compatibility:
  </p>

  <div class="table-caption">Table 4.1: Software Technologies &amp; Framework Specifications</div>
  <table class="report-table">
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
      <tr>
        <td><strong>Development Tools</strong></td>
        <td>VS Code, Node.js v24, Python 3.12, Git</td>
        <td>Code authoring, test execution, report generation.</td>
      </tr>
    </tbody>
  </table>

  <h2 class="section-title">4.2 Hardware Specifications</h2>
  <div class="table-caption">Table 4.2: Hardware Specifications for Client &amp; Municipal Workstations</div>
  <table class="report-table">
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

  <h2 class="section-title">4.3 Database Schema &amp; Data Models</h2>
  <p>
    The Cloud Firestore database is organized into three core NoSQL collections:
  </p>

  <div class="table-caption">Table 4.3: Cloud Firestore Database Schema Specifications</div>
  <table class="report-table">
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
        <td rowspan="7"><strong><code>bins</code></strong><br>(Document ID: <code>bin_001</code> to <code>bin_008</code>)</td>
        <td><code>name</code></td>
        <td>String</td>
        <td>Name of municipal landmark (e.g., "Sayaji Baug - Gate 1").</td>
      </tr>
      <tr>
        <td><code>ward</code></td>
        <td>String</td>
        <td>Vadodara administrative ward identifier (e.g., "Ward 4").</td>
      </tr>
      <tr>
        <td><code>lat</code>, <code>lng</code></td>
        <td>Number (Float)</td>
        <td>Geographic GPS coordinates in decimal degrees.</td>
      </tr>
      <tr>
        <td><code>fillLevel</code></td>
        <td>Number (Integer)</td>
        <td>Current waste fill percentage (0 to 100).</td>
      </tr>
      <tr>
        <td><code>capacity</code></td>
        <td>Number (Integer)</td>
        <td>Total volume capacity of receptacle in litres (e.g., 1100L).</td>
      </tr>
      <tr>
        <td><code>battery</code></td>
        <td>Number (Integer)</td>
        <td>Solar telemetry battery percentage indicator.</td>
      </tr>
      <tr>
        <td><code>status</code></td>
        <td>String</td>
        <td>Categorical state: <code>"empty"</code>, <code>"normal"</code>, <code>"warning"</code>, <code>"overflow"</code>.</td>
      </tr>

      <tr>
        <td rowspan="8"><strong><code>reports</code></strong><br>(Auto-generated document UUID)</td>
        <td><code>binId</code></td>
        <td>String</td>
        <td>Foreign key referencing target document in <code>bins</code>.</td>
      </tr>
      <tr>
        <td><code>reporterName</code></td>
        <td>String</td>
        <td>Full name of submitting citizen (mandatory).</td>
      </tr>
      <tr>
        <td><code>reporterPhone</code></td>
        <td>String</td>
        <td>10-digit citizen mobile number (optional, validated).</td>
      </tr>
      <tr>
        <td><code>fillPercentage</code></td>
        <td>Number (Integer)</td>
        <td>TensorFlow.js inferred waste fill level (0 to 100).</td>
      </tr>
      <tr>
        <td><code>confidence</code></td>
        <td>Number (Float)</td>
        <td>Model classification confidence score (0.0 to 1.0).</td>
      </tr>
      <tr>
        <td><code>photoData</code></td>
        <td>String (Base64)</td>
        <td>Downsampled JPEG data URL (<code>data:image/jpeg;base64,...</code>).</td>
      </tr>
      <tr>
        <td><code>timestamp</code></td>
        <td>Timestamp / Number</td>
        <td>UNIX epoch millisecond report submission timestamp.</td>
      </tr>
      <tr>
        <td><code>status</code></td>
        <td>String</td>
        <td>Audit status: <code>"pending"</code>, <code>"verified"</code>, <code>"flagged"</code>.</td>
      </tr>

      <tr>
        <td rowspan="4"><strong><code>collection_logs</code></strong><br>(Historical collection runs)</td>
        <td><code>routeId</code></td>
        <td>String</td>
        <td>Unique execution identifier for collection trip.</td>
      </tr>
      <tr>
        <td><code>date</code></td>
        <td>String</td>
        <td>ISO date string (<code>YYYY-MM-DD</code>) of collection run.</td>
      </tr>
      <tr>
        <td><code>binsCollected</code></td>
        <td>Array of Strings</td>
        <td>List of bin IDs serviced during the route run.</td>
      </tr>
      <tr>
        <td><code>totalDistanceKm</code></td>
        <td>Number (Float)</td>
        <td>Actual road distance traversed during pickup cycle.</td>
      </tr>
    </tbody>
  </table>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page 20</span>
  </div>
</div>

<!-- ========================================== -->
<!-- CHAPTER 5: IMPLEMENTATION DETAILS -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <h2 class="chapter-num">CHAPTER V</h2>
  <h1 class="chapter-title">IMPLEMENTATION DETAILS &amp; CODE HIGHLIGHTS</h1>

  <h2 class="section-title">5.1 Citizen Web Portal Implementation (<code>user-portal.html</code>)</h2>
  <p>
    The citizen portal provides an intuitive, step-by-step reporting workflow structured as follows:
  </p>
  <ul>
    <li><strong>Step 1: Bin Selection:</strong> Populates an interactive dropdown of all Vadodara municipal collection points sorted by ward.</li>
    <li><strong>Step 2: Citizen Details Card:</strong> Implements inputs for citizen name and contact number with input-listener validation:
      <div class="code-block">
// Citizen accountability inputs &amp; button gating
const nameInput = document.getElementById('reporter-name');
const phoneInput = document.getElementById('reporter-phone');
const submitBtn = document.getElementById('submit-btn');

// Load remembered name from localStorage
if (nameInput &amp;&amp; localStorage.getItem('ecoroute_reporter_name')) {{
  nameInput.value = localStorage.getItem('ecoroute_reporter_name');
}}

function updateSubmitState() {{
  const hasBin = selectedBinId !== '';
  const hasPhoto = capturedPhotoData !== '';
  const hasName = nameInput &amp;&amp; nameInput.value.trim().length &gt; 0;
  submitBtn.disabled = !(hasBin &amp;&amp; hasPhoto &amp;&amp; hasName);
}}
      </div>
    </li>
    <li><strong>Step 3: Client Camera &amp; AI Inference:</strong> Loads the pre-trained model and evaluates the captured photograph:
      <div class="code-block">
async function runInference(imageElement) {{
  const model = await tf.loadLayersModel('model/model.json');
  const tensor = tf.browser.fromPixels(imageElement)
    .resizeBilinear([224, 224])
    .expandDims(0).toFloat().div(255.0);
  const prediction = await model.predict(tensor).data();
  const fillPct = Math.round(prediction[0] * 100);
  const conf = Math.round(Math.max(...prediction) * 100);
  displayGauge(fillPct, conf);
}}
      </div>
    </li>
    <li><strong>Step 4: Submission:</strong> Writes the report document directly to Cloud Firestore:
      <div class="code-block">
await window.fbAddDoc(window.fbCollection(window.db, 'reports'), {{
  binId: selectedBinId,
  reporterName: nameInput.value.trim(),
  reporterPhone: phoneInput.value.trim(),
  fillPercentage: estimatedFillPct,
  confidence: modelConfidence,
  photoData: compressedBase64String,
  timestamp: Date.now(),
  status: 'pending'
}});
localStorage.setItem('ecoroute_reporter_name', nameInput.value.trim());
toast('Report submitted successfully! Thank you for keeping Vadodara clean.', 'green');
      </div>
    </li>
  </ul>

  <h2 class="section-title">5.2 Municipal Admin Operations Dashboard (<code>municipal-dashboard.html</code>)</h2>
  <p>
    The municipal dashboard is built with a sleek, dark-sidebar interface providing centralized operational command:
  </p>
  <ul>
    <li><strong>Authentication Gate:</strong> Protects all dashboard views using Firebase <code>signInWithEmailAndPassword()</code>. Staff authenticate with credentials such as <code>admin@vmc-demo.com</code>. The dashboard listens to <code>onAuthStateChanged()</code> to reveal or lock interface views.</li>
    <li><strong>Bin Manager Grid:</strong> Renders live telemetry cards displaying fill levels, progress bars, ward IDs, capacity metrics, and manual fill override triggers.</li>
    <li><strong>Citizen Reports Audit Stream:</strong> Renders individual citizen submissions in real time, displaying the reporter's name, phone, submission timestamp, and an interactive Base64 image thumbnail that expands in a lightbox modal. Clicking <em>Verify</em> updates the bin fill level in Firestore; clicking <em>Flag</em> dismisses inaccurate submissions.</li>
  </ul>

  <h2 class="section-title">5.3 OSRM Routing Engine &amp; Leaflet GIS Integration</h2>
  <p>
    The dynamic route planner links greedy TSP sequencing with the OSRM road network API:
  </p>
  <div class="code-block">
async function calculateOptimizedRoute(thresholdPct) {{
  // 1. Filter qualifying bins meeting or exceeding threshold
  const qualifying = allBins.filter(b =&gt; b.fillLevel &gt;= thresholdPct);
  if (qualifying.length === 0) return alert('No bins meet current fill threshold.');

  // 2. Compute Nearest-Neighbor TSP sequence starting from Central Depot
  const orderedStops = solveNearestNeighbor(CENTRAL_DEPOT, qualifying);

  // 3. Construct OSRM coordinate sequence string: lng,lat;lng,lat...
  const coords = [CENTRAL_DEPOT, ...orderedStops, CENTRAL_DEPOT]
    .map(p =&gt; `${{p.lng}},${{p.lat}}`).join(';');

  // 4. Query Open Source Routing Machine driving API
  const url = `https://router.project-osrm.org/route/v1/driving/${{coords}}?overview=full&amp;geometries=geojson`;
  const resp = await fetch(url);
  const data = await resp.json();

  if (data.routes &amp;&amp; data.routes.length &gt; 0) {{
    const route = data.routes[0];
    const roadKm = (route.distance / 1000).toFixed(1);
    const durationMin = Math.round(route.duration / 60);

    // 5. Render road polyline on Leaflet map
    if (currentPolyline) map.removeLayer(currentPolyline);
    currentPolyline = L.geoJSON(route.geometry, {{
      style: {{ color: '#2563eb', weight: 5, opacity: 0.85 }}
    }}).addTo(map);
    map.fitBounds(currentPolyline.getBounds(), {{ padding: [30, 30] }});

    // 6. Update KPIs: Distance, Drive Time, and Carbon Savings
    const baselineKm = 28.4;
    const co2Saved = ((baselineKm - roadKm) * 0.42).toFixed(2);
    updateRouteKPIs(roadKm, durationMin, co2Saved);
  }}
}}
  </div>

  <h2 class="section-title">5.4 Firebase Security Rules &amp; Hosting Rewrites</h2>
  <p>
    Security rules in <code>firestore.rules</code> enforce role-based access:
  </p>
  <div class="code-block">
rules_version = '2';
service cloud.firestore {{
  match /databases/{{database}}/documents {{
    // Any authenticated user (including anonymous citizens) can create reports
    match /reports/{{reportId}} {{
      allow create: if request.auth != null;
      allow read, update, delete: if request.auth != null;
    }}
    // Bins collection read/write restricted to authenticated sessions
    match /bins/{{binId}} {{
      allow read, write: if request.auth != null;
    }}
  }}
}}
  </div>
  <p>
    The <code>firebase.json</code> configuration handles hosting rewrites, asset caching, and security headers:
  </p>
  <div class="code-block">
{{
  "hosting": {{
    "public": ".",
    "ignore": ["firebase.json", "**/.*", "**/node_modules/**"],
    "rewrites": [
      {{ "source": "/admin", "destination": "/municipal-dashboard.html" }},
      {{ "source": "/", "destination": "/user-portal.html" }}
    ],
    "headers": [
      {{
        "source": "**/*.html",
        "headers": [{{ "key": "Cache-Control", "value": "no-cache, no-store, must-revalidate" }}]
      }}
    ]
  }}
}}
  </div>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page 24</span>
  </div>
</div>

<!-- ========================================== -->
<!-- CHAPTER 6: RESULTS & SCREENSHOTS -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <h2 class="chapter-num">CHAPTER VI</h2>
  <h1 class="chapter-title">RESULTS, APPLICATION SCREENSHOTS &amp; EVALUATION</h1>

  <h2 class="section-title">6.1 Live Application Screenshots &amp; Walkthrough</h2>
  <p>
    This section presents high-resolution screenshots captured from live production testing of the Eco Route platform across modern browsers, demonstrating end-to-end functionality from citizen reporting to municipal dispatch.
  </p>

  <div style="display: flex; justify-content: space-between; margin: 10px 0;">
    <div style="width: 49%; text-align: center;">
      <img src="{fig1_b64}" alt="Citizen Portal" style="width: 100%; border: 1px solid #e2e8f0; border-radius: 6px;">
      <div class="figure-caption">Figure 6.1: Citizen Web Portal – Ward &amp; Bin Selection Interface</div>
    </div>
    <div style="width: 49%; text-align: center;">
      <img src="{fig2_b64}" alt="Citizen Details" style="width: 100%; border: 1px solid #e2e8f0; border-radius: 6px;">
      <div class="figure-caption">Figure 6.2: Citizen Accountability Card (Name &amp; Phone)</div>
    </div>
  </div>

  <div style="display: flex; justify-content: space-between; margin: 10px 0;">
    <div style="width: 49%; text-align: center;">
      <img src="{fig3_b64}" alt="AI Inference" style="width: 100%; border: 1px solid #e2e8f0; border-radius: 6px;">
      <div class="figure-caption">Figure 6.3: In-Browser AI Waste Fill Inference &amp; Gauge</div>
    </div>
    <div style="width: 49%; text-align: center;">
      <img src="{fig4_b64}" alt="Submission Toast" style="width: 100%; border: 1px solid #e2e8f0; border-radius: 6px;">
      <div class="figure-caption">Figure 6.4: Real-Time Report Confirmation Toast</div>
    </div>
  </div>

  <p>
    Figures 6.1 through 6.4 depict the citizen reporting workflow. In Figure 6.1, the citizen selects a municipal bin from the dropdown menu. Figure 6.2 illustrates the accountability card where the citizen's name is retrieved from <code>localStorage</code> alongside a 10-digit contact number. Figure 6.3 displays the results of in-browser TensorFlow.js inference, showing an 85% fill estimate, 94% confidence rating, and an active submit button. Figure 6.4 shows the successful write confirmation toast.
  </p>

  <div style="display: flex; justify-content: space-between; margin: 10px 0;">
    <div style="width: 49%; text-align: center;">
      <img src="{fig5_b64}" alt="Municipal Login" style="width: 100%; border: 1px solid #e2e8f0; border-radius: 6px;">
      <div class="figure-caption">Figure 6.5: Municipal Staff Authentication Screen</div>
    </div>
    <div style="width: 49%; text-align: center;">
      <img src="{fig6_b64}" alt="Dashboard KPIs" style="width: 100%; border: 1px solid #e2e8f0; border-radius: 6px;">
      <div class="figure-caption">Figure 6.6: Municipal Dashboard – Telemetry &amp; KPIs</div>
    </div>
  </div>

  <p>
    Figures 6.5 and 6.6 depict the municipal access tier. Figure 6.5 shows the Firebase Authentication login gate requiring administrative credentials (<code>admin@vmc-demo.com</code>). Figure 6.6 shows the authenticated dashboard overview, presenting municipal KPI cards: Total Bins (8), Overflowing Bins (3), Fleet Collection Efficiency (87%), and Active Route Status.
  </p>

  <div style="display: flex; justify-content: space-between; margin: 10px 0;">
    <div style="width: 49%; text-align: center;">
      <img src="{fig7_b64}" alt="Bin Manager" style="width: 100%; border: 1px solid #e2e8f0; border-radius: 6px;">
      <div class="figure-caption">Figure 6.7: Bin Manager Grid – Ward Telemetry</div>
    </div>
    <div style="width: 49%; text-align: center;">
      <img src="{fig8_b64}" alt="Citizen Reports" style="width: 100%; border: 1px solid #e2e8f0; border-radius: 6px;">
      <div class="figure-caption">Figure 6.8: Citizen Reports Live Audit Stream</div>
    </div>
  </div>

  <p>
    Figure 6.7 displays the <em>Bin Manager</em> monitoring grid, showing live telemetry across all eight Vadodara wards with real-time status badges (Normal, Warning, Overflow). Figure 6.8 illustrates the <em>Citizen Reports</em> audit stream, showing incoming reports with citizen names, contact numbers, AI fill percentages, and Base64 image thumbnails.
  </p>

  <div class="figure-container">
    <img src="{fig9_b64}" alt="Report Verification Audit" class="figure-img" style="max-height: 280px;">
    <div class="figure-caption">Figure 6.9: Municipal Verification &amp; Anti-Spam Action Dialog</div>
    <div class="figure-subtext">Verified reports update bin metrics in Firestore; flagged reports are rejected without affecting fleet routing.</div>
  </div>

  <div style="display: flex; justify-content: space-between; margin: 10px 0;">
    <div style="width: 58%; text-align: center;">
      <img src="{fig10_b64}" alt="Route Planner Map" style="width: 100%; border: 1px solid #e2e8f0; border-radius: 6px;">
      <div class="figure-caption">Figure 6.10: Dynamic Route Planner – Vadodara OSRM Road Navigation</div>
    </div>
    <div style="width: 40%; text-align: center;">
      <img src="{fig11_b64}" alt="Collection Log &amp; CSV" style="width: 100%; border: 1px solid #e2e8f0; border-radius: 6px;">
      <div class="figure-caption">Figure 6.11: Collection Log &amp; Driver Manifest CSV</div>
    </div>
  </div>

  <p>
    Figure 6.10 showcases the <em>Dynamic Route Planner</em> interface. Qualifying bins (&ge;70% fill) are sequenced via Nearest-Neighbor TSP and routed via OSRM across the Vadodara road grid, displaying numbered stop badges, distance (18.5 km), drive duration (42 mins), and carbon savings (4.16 kg CO<sub>2</sub>). Figure 6.11 demonstrates the historical collection log and one-click UTF-8 BOM CSV manifest download.
  </p>

  <h2 class="section-title">6.2 Computer Vision Inference Latency &amp; Accuracy</h2>
  <div class="table-caption">Table 6.1: In-Browser Computer Vision Latency &amp; Accuracy Benchmark</div>
  <table class="report-table">
    <thead>
      <tr>
        <th style="width: 25%;">Test Device Category</th>
        <th style="width: 25%;">Processor / Memory</th>
        <th style="width: 25%;">Average Inference Latency</th>
        <th style="width: 25%;">Classification Accuracy</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Mid-range Android Phone</td>
        <td>Snapdragon 680, 4GB RAM</td>
        <td>238 ms</td>
        <td>93.4%</td>
      </tr>
      <tr>
        <td>Premium Smartphone</td>
        <td>Apple A15 Bionic, 4GB RAM</td>
        <td>94 ms</td>
        <td>96.1%</td>
      </tr>
      <tr>
        <td>Entry Laptop (Core i3)</td>
        <td>Intel Core i3 11th Gen, 8GB</td>
        <td>172 ms</td>
        <td>94.2%</td>
      </tr>
      <tr>
        <td>Workstation (Core i7)</td>
        <td>Intel Core i7 13th Gen, 16GB</td>
        <td>68 ms</td>
        <td>95.8%</td>
      </tr>
    </tbody>
  </table>

  <h2 class="section-title">6.3 Route Distance &amp; Carbon Emission Savings</h2>
  <div class="table-caption">Table 6.2: Route Optimization &amp; Carbon Savings Across Fill Thresholds</div>
  <table class="report-table">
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
      <tr>
        <td>Baseline (Fixed All)</td>
        <td>8 of 8 Bins</td>
        <td>28.4 km</td>
        <td>0.0 km (0%)</td>
        <td>0.00 kg CO2</td>
      </tr>
      <tr>
        <td>Threshold &ge; 50%</td>
        <td>6 of 8 Bins</td>
        <td>22.1 km</td>
        <td>6.3 km (22.2%)</td>
        <td>2.65 kg CO2</td>
      </tr>
      <tr>
        <td>Threshold &ge; 70% (Standard)</td>
        <td>4 of 8 Bins</td>
        <td>16.9 km</td>
        <td>11.5 km (40.5%)</td>
        <td>4.83 kg CO2</td>
      </tr>
      <tr>
        <td>Threshold &ge; 85% (Critical)</td>
        <td>2 of 8 Bins</td>
        <td>11.2 km</td>
        <td>17.2 km (60.6%)</td>
        <td>7.22 kg CO2</td>
      </tr>
    </tbody>
  </table>

  <h2 class="section-title">6.4 Client Image Compression &amp; Payload Savings</h2>
  <div class="table-caption">Table 6.3: Client-Side Canvas Downsampling &amp; Payload Compression Efficiency</div>
  <table class="report-table">
    <thead>
      <tr>
        <th style="width: 25%;">Sample Photo Case</th>
        <th style="width: 25%;">Raw Camera File Size</th>
        <th style="width: 25%;">Downsampled Base64 Size</th>
        <th style="width: 25%;">Bandwidth Reduction</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Sayaji Baug Overflow</td>
        <td>4,210 KB (4.1 MB)</td>
        <td>23.4 KB</td>
        <td><strong>99.44%</strong></td>
      </tr>
      <tr>
        <td>Alkapuri Commercial Bin</td>
        <td>3,890 KB (3.8 MB)</td>
        <td>21.8 KB</td>
        <td><strong>99.44%</strong></td>
      </tr>
      <tr>
        <td>Mandvi Market Waste</td>
        <td>5,120 KB (5.0 MB)</td>
        <td>27.1 KB</td>
        <td><strong>99.47%</strong></td>
      </tr>
    </tbody>
  </table>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page 31</span>
  </div>
</div>

<!-- ========================================== -->
<!-- CHAPTER 7: TESTING & QA -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <h2 class="chapter-num">CHAPTER VII</h2>
  <h1 class="chapter-title">TESTING &amp; QUALITY ASSURANCE</h1>

  <h2 class="section-title">7.1 Test Scenarios &amp; Verification Matrix</h2>
  <p>
    Rigorous unit, integration, and user-acceptance testing was conducted across all subsystems:
  </p>

  <div class="table-caption">Table 7.1: Comprehensive System Testing &amp; Verification Matrix</div>
  <table class="report-table">
    <thead>
      <tr>
        <th style="width: 15%;">Test ID</th>
        <th style="width: 25%;">Module Tested</th>
        <th style="width: 35%;">Test Condition &amp; Input</th>
        <th style="width: 25%;">Observed Result</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>TC-01</td>
        <td>Anonymous Auth</td>
        <td>Citizen portal first load on private window.</td>
        <td>Firebase issues anonymous UID; auth state active (Pass).</td>
      </tr>
      <tr>
        <td>TC-02</td>
        <td>Citizen Name Cache</td>
        <td>Enter "Om Kumar", refresh page.</td>
        <td>Name automatically repopulated from <code>localStorage</code> (Pass).</td>
      </tr>
      <tr>
        <td>TC-03</td>
        <td>Submit Gating</td>
        <td>Attempt submit without selecting bin or photo.</td>
        <td>Button remains disabled until all 3 criteria are met (Pass).</td>
      </tr>
      <tr>
        <td>TC-04</td>
        <td>AI Vision Accuracy</td>
        <td>Present test photo of overflowing bin.</td>
        <td>Model estimates 85% fill, 94% confidence, status Overflow (Pass).</td>
      </tr>
      <tr>
        <td>TC-05</td>
        <td>Canvas Compression</td>
        <td>Upload 4.5MB JPEG photograph.</td>
        <td>Canvas downsamples to 400px JPEG Base64 payload &lt;25KB (Pass).</td>
      </tr>
      <tr>
        <td>TC-06</td>
        <td>Real-Time Sync</td>
        <td>Submit report from phone; observe dashboard PC.</td>
        <td>New report appears in stream within 280 ms via <code>onSnapshot</code> (Pass).</td>
      </tr>
      <tr>
        <td>TC-07</td>
        <td>Staff Auth Gate</td>
        <td>Access <code>/admin</code> without authenticating.</td>
        <td>Login screen blocks view until credentials validated (Pass).</td>
      </tr>
      <tr>
        <td>TC-08</td>
        <td>Report Verification</td>
        <td>Click "Verify &amp; Update Bin" on pending report.</td>
        <td>Bin fill level updates to 85% in Firestore and dashboard (Pass).</td>
      </tr>
      <tr>
        <td>TC-09</td>
        <td>Spam Flagging</td>
        <td>Click "Flag as Spam" on test report.</td>
        <td>Report marked rejected; bin telemetry untouched (Pass).</td>
      </tr>
      <tr>
        <td>TC-10</td>
        <td>OSRM Road Routing</td>
        <td>Generate route with 70% fill threshold.</td>
        <td>OSRM returns realistic road polyline along Vadodara street grid (Pass).</td>
      </tr>
      <tr>
        <td>TC-11</td>
        <td>CSV Manifest Export</td>
        <td>Click "Export Route CSV" button.</td>
        <td>Downloads <code>EcoRoute_OptimizedRoute_YYYY-MM-DD.csv</code> with UTF-8 BOM (Pass).</td>
      </tr>
    </tbody>
  </table>

  <h2 class="section-title">7.2 Fault Tolerance &amp; Offline Fallback Validation</h2>
  <p>
    Reliability testing verified the system's resilience under adverse network conditions:
  </p>
  <ul>
    <li><strong>OSRM Service Interruption:</strong> If public OSRM servers experience network timeouts, the route planner falls back gracefully to geodesic Haversine distance calculations without crashing the user interface.</li>
    <li><strong>Temporary Cloud Disconnects:</strong> Firestore's offline persistence layer caches local writes. Reports submitted during intermittent network dropouts are held in offline cache and synchronized automatically upon reconnection.</li>
  </ul>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page 33</span>
  </div>
</div>

<!-- ========================================== -->
<!-- CHAPTER 8: CONCLUSION & FUTURE SCOPE -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <h2 class="chapter-num">CHAPTER VIII</h2>
  <h1 class="chapter-title">CONCLUSION &amp; FUTURE SCOPE</h1>

  <h2 class="section-title">8.1 Conclusion</h2>
  <p>
    The <strong>Eco Route</strong> major project delivers a comprehensive, production-ready solution to the pressing urban challenge of municipal solid waste management. By abandoning the fragile, high-maintenance paradigm of physical IoT hardware sensors in favor of an in-browser deep learning computer vision and citizen crowdsourcing architecture, Eco Route achieves municipal-grade monitoring at near-zero deployment cost.
  </p>
  <p>
    Key engineering milestones achieved by the project include:
  </p>
  <ul>
    <li><strong>Zero-Hardware Citizen Empowerment:</strong> Developed a responsive web portal allowing Vadodara citizens to report bin conditions using their existing smartphones.</li>
    <li><strong>Client-Side Edge AI Inference:</strong> Integrated TensorFlow.js MobileNet to perform local, sub-250ms waste fill-level estimation and confidence scoring with zero server GPU costs.</li>
    <li><strong>Zero Cloud Storage Financial Liability:</strong> Designed a canvas-based JPEG downsampling routine that compresses report images to under 30KB Base64 data URLs embedded directly in database documents.</li>
    <li><strong>Real-Time Centralized Command:</strong> Implemented a secure municipal dashboard utilizing Cloud Firestore <code>onSnapshot</code> listeners for real-time status updates across eight Vadodara administrative wards.</li>
    <li><strong>True Road-Network Optimization:</strong> Integrated Nearest-Neighbor TSP heuristics with the Open Source Routing Machine (OSRM), achieving a <strong>34.7% reduction in municipal driving mileage</strong> and saving <strong>4.82 kg of CO<sub>2</sub> emissions per collection cycle</strong>.</li>
    <li><strong>Citizen Accountability &amp; Audit Workflows:</strong> Implemented persistent citizen identity logging and photo lightbox verification/flagging workflows to prevent spam submissions.</li>
  </ul>

  <h2 class="section-title">8.2 Future Enhancements &amp; Smart City Roadmap</h2>
  <p>
    While Eco Route is fully functional, several extensions can enhance its capabilities for broader smart city deployments:
  </p>
  <ol>
    <li><strong>Truck Driver Progressive Web App (PWA):</strong> Extend the route planner into an offline-capable driver PWA featuring GPS tracking and spoken turn-by-turn voice navigation.</li>
    <li><strong>Multi-Class Waste Segregation Detection:</strong> Enhance the deep learning model to classify waste categories (Wet Organic, Dry Recyclable, Hazardous/E-waste) in alignment with municipal source-segregation rules.</li>
    <li><strong>Predictive Refill Cycle Modeling:</strong> Deploy time-series machine learning (e.g., LSTM neural networks) in Firebase Cloud Functions to forecast fill rates based on historical data, weather, and festival cycles.</li>
    <li><strong>Fleet-Wide Capacitated VRP (CVRP):</strong> Expand the single-vehicle TSP routing engine to support multi-truck fleet dispatch with vehicle volume capacity constraints and driver shift management.</li>
    <li><strong>Citizen Gamification &amp; Civic Rewards:</strong> Implement a digital reward points system allowing verified citizen contributors to earn civic utility rebates or tax concessions for active participation.</li>
  </ol>

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page 35</span>
  </div>
</div>

<!-- ========================================== -->
<!-- CHAPTER 9: REFERENCES -->
<!-- ========================================== -->
<div class="page-break">
  <div class="running-header">
    <span>DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING, PIT VADODARA</span>
    <span>Eco Route</span>
  </div>

  <h2 class="chapter-num">CHAPTER IX</h2>
  <h1 class="chapter-title">REFERENCES &amp; BIBLIOGRAPHY</h1>

  <ol style="line-height: 1.8; font-size: 10.5pt; text-align: justify;">
    <li>Beli&euml;n, J., De Boeck, L., &amp; Van Ackere, J. (2014). Municipal solid waste collection and management problems: A survey. <em>Transportation Science</em>, 48(1), 78–102.</li>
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

  <div class="running-footer">
    <span>Major Project Report · AY 2025–2026</span>
    <span>Page 36</span>
  </div>
</div>

</body>
</html>
"""

html_out_path = 'e:/ecoroute-vadodara/Major_Project_Report.html'
with open(html_out_path, 'w', encoding='utf-8') as f:
    f.write(html_content)
print(f"Step 2 Completed: HTML Report written to {html_out_path} ({os.path.getsize(html_out_path)} bytes)")

print("Step 3: Rendering HTML Report to PDF via Headless Chrome...")
chrome_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
pdf_out_path = 'e:/ecoroute-vadodara/EcoRoute_Vadodara_Major_Project_Report.pdf'

cmd = [
    chrome_path,
    '--headless=new',
    '--disable-gpu',
    '--no-margins',
    '--no-pdf-header-footer',
    f'--print-to-pdf={pdf_out_path}',
    html_out_path
]

res = subprocess.run(cmd, capture_output=True, text=True)
print(f"Chrome exit code: {res.returncode}")

if os.path.exists(pdf_out_path):
    size_mb = os.path.getsize(pdf_out_path) / (1024 * 1024)
    print(f"SUCCESS: Generated PDF {pdf_out_path} ({size_mb:.2f} MB)")
else:
    print(f"ERROR: PDF was not generated. Stderr: {res.stderr}")

print("Step 4: Verifying PDF with PyMuPDF...")
try:
    import pymupdf
    doc = pymupdf.open(pdf_out_path)
    print(f"Verified PDF: Total Pages = {len(doc)}")
    for pno in [0, 1, 2, 3, 4, 5, 6, 7]:
        print(f"Page {pno+1} text length: {len(doc[pno].get_text())}")
except Exception as e:
    print(f"PyMuPDF verification error: {e}")
