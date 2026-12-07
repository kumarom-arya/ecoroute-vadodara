Project: EcoRoute AI — Vadodara Municipal Corporation waste management system
Two portals, one Firebase backend, no physical IoT sensors:
1. user-portal.html — citizen clicks bin photo, in-browser AI estimates fill%, submits report
2. municipal-dashboard.html — VMC admin dashboard, shows bins, runs AI cycle-detection
   (learns each bin's refill frequency from report history), generates optimized
   next-day collection route.
Current state: both files work via localStorage key "ecoroute_reports" as a stub backend.
Goal: replace the stub with Firebase (Firestore + Storage + Auth + Hosting), replace
the image heuristic with a trained TF.js model, replace straight-line routing with
real OSRM road routing. Keep all existing CSS/branding untouched — only touch data-layer
and AI functions named in each prompt.