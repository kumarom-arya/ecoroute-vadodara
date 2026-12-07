import { initializeApp } from "firebase/app";
import { getFirestore, collection, addDoc } from "firebase/firestore";
import { firebaseConfig } from "./firebase-config.js";

const app = initializeApp(firebaseConfig);
const db = getFirestore(app);

async function seedTestData() {
  console.log("Seeding synthetic reports for cycle detection testing...");
  const now = Date.now();
  const ONE_DAY_MS = 86400000;
  const reportsCol = collection(db, "reports");

  const reports = [];

  // Bin #1: fill=85 every 1 day for the last 15 days (15 reports total)
  // Gaps: 1 day between consecutive reports
  for (let day = 15; day >= 1; day--) {
    const timestamp = now - day * ONE_DAY_MS;
    reports.push({
      binId: 1,
      userId: `synthetic_bin1_d${day}`,
      fill: 85,
      confidence: "high",
      photoUrl: "",
      timestamp: timestamp
    });
  }

  // Bin #2: fill=85 every 3 days for the last 15 days (5 reports total: days 15, 12, 9, 6, 3)
  // Gaps: 3 days between consecutive reports
  for (let i = 5; i >= 1; i--) {
    const day = i * 3; // 15, 12, 9, 6, 3
    const timestamp = now - day * ONE_DAY_MS;
    reports.push({
      binId: 2,
      userId: `synthetic_bin2_d${day}`,
      fill: 85,
      confidence: "high",
      photoUrl: "",
      timestamp: timestamp
    });
  }

  console.log(`Inserting ${reports.length} synthetic reports into Firestore...`);
  for (let i = 0; i < reports.length; i++) {
    const r = reports[i];
    const docRef = await addDoc(reportsCol, r);
    const dateStr = new Date(r.timestamp).toISOString().split('T')[0];
    console.log(`[${i + 1}/${reports.length}] Added report for Bin #${r.binId}: fill=${r.fill}%, date=${dateStr}, id=${docRef.id}`);
  }

  console.log("Seeding synthetic reports completed successfully!");
  process.exit(0);
}

seedTestData().catch(err => {
  console.error("Error seeding synthetic test data:", err);
  process.exit(1);
});
