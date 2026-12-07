# EcoRoute AI — Vadodara Smart Waste Management

A sensor-free smart waste monitoring and route optimization platform for the **Vadodara Municipal Corporation (VMC)** powered by citizen photo reporting, in-browser TensorFlow.js image classification, Firebase, and OSRM road routing.

## Architecture

EcoRoute AI connects three role-based web portals to a single Cloud Firestore backend without requiring physical IoT bin sensors:

1. **Citizen Portal (`user-portal.html` -> `/`)**
   - Citizens sign in with Firebase Email/Password authentication, select or geolocate nearby bins on a Leaflet map, and capture or upload bin photos.
   - An in-browser **TensorFlow.js** model (`/model`) classifies bin fullness (`empty`, `half`, `full`) and estimates fill percentage before submitting reports to Firestore.
   - Displays live collection clearance notifications for citizens.
2. **Municipal Admin Dashboard (`municipal-dashboard.html` -> `/admin`)**
   - Restricted to `staff` accounts via Firebase Auth and `firestore.rules`.
   - Provides live Firestore `onSnapshot` telemetry across Vadodara bins, citizen report auditing/verification, and AI refill-cycle detection from historical reports.
   - Computes an optimized pickup sequence (Nearest-Neighbor heuristic) for bins above the fill threshold and queries the **OSRM** driving API (`router.project-osrm.org`) to plot real street polylines on Leaflet maps with CSV manifest export.
3. **Driver Operations Portal (`driver-portal.html` -> `/driver`)**
   - Restricted to `driver` (or `staff`) accounts.
   - Lists prioritized bins flagged for pickup, links to turn-by-turn navigation, and records photographic clearance proof when bins are emptied.

```
Citizen (user-portal.html) ──► TF.js (/model) ──► Cloud Firestore ◄──► Municipal Admin (municipal-dashboard.html) ──► OSRM API
                                                        ▲
                                                        │
                                              Driver (driver-portal.html)
```

## Tech Stack

- **Frontend:** HTML5, CSS3, Vanilla ES Modules, Leaflet (`1.9.4`) with OpenStreetMap tiles
- **In-Browser AI:** TensorFlow.js (`3.21.0`) + Teachable Machine image model (`model/model.json`, `model/weights.bin`, `model/metadata.json`)
- **Road Routing:** OSRM Driving API (`router.project-osrm.org`) + Nearest-Neighbor TSP heuristic
- **Backend & Hosting:** Firebase Authentication (Email/Password), Cloud Firestore (with role-based `firestore.rules`), Firebase Hosting (`firebase.json`)

## Live Deployed URLs

Hosted on Firebase Hosting (project `ecoroute-vadodara`, `.firebaserc` / `firebase.json`):

- **Citizen Portal:** https://ecoroute-vadodara.web.app (also https://ecoroute-vadodara.firebaseapp.com) -> `user-portal.html`
- **Municipal Admin Dashboard:** https://ecoroute-vadodara.web.app/admin -> `municipal-dashboard.html`
- **Driver Operations Portal:** https://ecoroute-vadodara.web.app/driver -> `driver-portal.html`

## Run Locally

1. Install dependencies (for Node helper scripts) and Firebase CLI if needed:
   ```bash
   npm install
   ```
2. Serve the project over HTTP (required for ES modules and loading `/model/model.json`):
   ```bash
   npm start
   ```
   This runs `firebase serve --only hosting --port 5000` (configured in `package.json`). You can also use any static HTTP server such as `python -m http.server 5000`.

## Deploy to Firebase

1. Authenticate with Firebase CLI:
   ```bash
   firebase login
   ```
2. Deploy Firestore rules and Hosting together:
   ```bash
   npm run deploy
   ```
   Or deploy individually:
   ```bash
   npm run deploy:rules
   npm run deploy:hosting
   ```

## Creating Staff & Driver Accounts in Firebase Console

`firestore.rules` enforces role-based access by checking `/users/{uid}.role` (`"staff"` or `"driver"`).

1. In the **Firebase Console**, go to **Build > Authentication > Users** and click **Add user**.
2. Create the staff/driver email and password account, then copy its **User UID**.
3. Go to **Build > Firestore Database**, open (or create) the `users` collection, and click **Add document**.
4. Set **Document ID** to the copied **User UID**, and add these fields:
   - `uid` (string): `<User UID>`
   - `email` (string): `<user email>`
   - `name` (string): Display name
   - `phone` (string): Phone number
   - `role` (string): `"staff"` for Municipal Dashboard access, or `"driver"` for Driver Portal access.

### Optional Data Scripts

- `seed-bins.mjs`: Seeds the 12 default Vadodara bins into Firestore.
- `seed-users.mjs`: Syncs `/users/{uid}` documents for staff/driver demo accounts (requires `VMC_ADMIN_PASSWORD` and `VMC_DRIVER_PASSWORD` environment variables).
- `reset-data.mjs`: Resets reports, notifications, collection logs, and bins (requires `VMC_ADMIN_PASSWORD` environment variable).
