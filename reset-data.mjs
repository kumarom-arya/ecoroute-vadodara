import { initializeApp } from "firebase/app";
import { getFirestore, collection, getDocs, doc, deleteDoc, setDoc } from "firebase/firestore";
import { getAuth, signInWithEmailAndPassword } from "firebase/auth";
import { firebaseConfig } from "./firebase-config.js";

const app = initializeApp(firebaseConfig);
const db = getFirestore(app);
const auth = getAuth(app);

const defaultBins = [
  {id:1,  name:"Alkapuri Circle",    lat:22.3119,lng:73.1723, zone:"West",    fill:45, history:[20,28,35,40,45], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 13", reportSource:"system", collectionStatus:"idle", lastCollectedPhoto:null, lastCollectedBy:null, lastCollectedAt:null},
  {id:2,  name:"Sayajigunj Market",  lat:22.3205,lng:73.1851, zone:"Central", fill:82, history:[50,60,68,75,82], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 12", reportSource:"system", collectionStatus:"idle", lastCollectedPhoto:null, lastCollectedBy:null, lastCollectedAt:null},
  {id:3,  name:"Fatehgunj Road",     lat:22.3302,lng:73.1887, zone:"North",   fill:35, history:[45,40,38,36,35], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 14", reportSource:"system", collectionStatus:"idle", lastCollectedPhoto:null, lastCollectedBy:null, lastCollectedAt:null},
  {id:4,  name:"Railway Station",    lat:22.3167,lng:73.1924, zone:"Central", fill:91, history:[60,70,78,85,91], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 11", reportSource:"system", collectionStatus:"idle", lastCollectedPhoto:null, lastCollectedBy:null, lastCollectedAt:null},
  {id:5,  name:"Manjalpur Cross",    lat:22.2763,lng:73.1892, zone:"South",   fill:55, history:[30,38,44,50,55], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 14", reportSource:"system", collectionStatus:"idle", lastCollectedPhoto:null, lastCollectedBy:null, lastCollectedAt:null},
  {id:6,  name:"Gotri Road",         lat:22.3382,lng:73.1654, zone:"North",   fill:68, history:[40,48,55,62,68], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 13", reportSource:"system", collectionStatus:"idle", lastCollectedPhoto:null, lastCollectedBy:null, lastCollectedAt:null},
  {id:7,  name:"Khanderao Market",   lat:22.3072,lng:73.1850, zone:"Central", fill:77, history:[45,55,63,70,77], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 12", reportSource:"system", collectionStatus:"idle", lastCollectedPhoto:null, lastCollectedBy:null, lastCollectedAt:null},
  {id:8,  name:"Productivity Rd",    lat:22.3245,lng:73.1600, zone:"North",   fill:22, history:[40,35,30,26,22], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 15", reportSource:"system", collectionStatus:"idle", lastCollectedPhoto:null, lastCollectedBy:null, lastCollectedAt:null},
  {id:9,  name:"Waghodia Road",      lat:22.3015,lng:73.2050, zone:"East",    fill:88, history:[55,65,74,82,88], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 12", reportSource:"system", collectionStatus:"idle", lastCollectedPhoto:null, lastCollectedBy:null, lastCollectedAt:null},
  {id:10, name:"Old Padra Road",     lat:22.2920,lng:73.1755, zone:"South",   fill:62, history:[35,42,50,57,62], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 13", reportSource:"system", collectionStatus:"idle", lastCollectedPhoto:null, lastCollectedBy:null, lastCollectedAt:null},
  {id:11, name:"Harni Road",         lat:22.3445,lng:73.2012, zone:"East",    fill:41, history:[50,47,44,43,41], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 14", reportSource:"system", collectionStatus:"idle", lastCollectedPhoto:null, lastCollectedBy:null, lastCollectedAt:null},
  {id:12, name:"Sama Road",          lat:22.3350,lng:73.2100, zone:"East",    fill:73, history:[40,50,58,66,73], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 13", reportSource:"system", collectionStatus:"idle", lastCollectedPhoto:null, lastCollectedBy:null, lastCollectedAt:null},
];

async function resetAllData() {
  const adminPass = process.env.VMC_ADMIN_PASSWORD;
  if (!adminPass) {
    console.error("Missing VMC_ADMIN_PASSWORD environment variable.");
    process.exit(1);
  }
  console.log("Authenticating as municipal staff...");
  await signInWithEmailAndPassword(auth, "admin@vmc-demo.com", adminPass);
  console.log("Authentication successful.");

  // 1. Delete all documents in 'reports' collection
  console.log("Deleting all reported data from 'reports' collection...");
  const repSnap = await getDocs(collection(db, "reports"));
  let deletedReportsCount = 0;
  for (const d of repSnap.docs) {
    await deleteDoc(doc(db, "reports", d.id));
    deletedReportsCount++;
  }
  console.log(`✓ Deleted ${deletedReportsCount} reports.`);

  // 2. Delete all documents in 'notifications' collection
  console.log("Deleting all notifications...");
  const notifSnap = await getDocs(collection(db, "notifications"));
  let deletedNotifsCount = 0;
  for (const d of notifSnap.docs) {
    await deleteDoc(doc(db, "notifications", d.id));
    deletedNotifsCount++;
  }
  console.log(`✓ Deleted ${deletedNotifsCount} notifications.`);

  // 3. Delete all documents in 'collection_logs' collection if any
  try {
    const logSnap = await getDocs(collection(db, "collection_logs"));
    let deletedLogsCount = 0;
    for (const d of logSnap.docs) {
      await deleteDoc(doc(db, "collection_logs", d.id));
      deletedLogsCount++;
    }
    console.log(`✓ Deleted ${deletedLogsCount} collection logs.`);
  } catch (e) {
    console.log("No collection_logs found or accessible.");
  }

  // 4. Reset bins collection to clean defaults
  console.log("Resetting bins collection to clean initial state...");
  for (const b of defaultBins) {
    await setDoc(doc(db, "bins", String(b.id)), b);
  }
  console.log(`✓ Reset all ${defaultBins.length} bins to clean initial state.`);

  console.log("\n=================================");
  console.log("ALL REPORTED DATA REMOVED SUCCESSFULLY!");
  console.log("=================================");
  process.exit(0);
}

resetAllData().catch(err => {
  console.error("Error resetting data:", err);
  process.exit(1);
});
