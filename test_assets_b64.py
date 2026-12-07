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

print("Encoding assets to Base64...")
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

print("All assets successfully encoded.")
