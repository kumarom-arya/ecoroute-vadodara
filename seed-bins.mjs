import { initializeApp } from "firebase/app";
import { getFirestore, doc, setDoc } from "firebase/firestore";
import { firebaseConfig } from "./firebase-config.js";

const app = initializeApp(firebaseConfig);
const db = getFirestore(app);

const bins = [
  {id:1,  name:"Alkapuri Circle",    lat:22.3119,lng:73.1723, zone:"West",    fill:45, history:[20,28,35,40,45], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 13", reportSource:"system"},
  {id:2,  name:"Sayajigunj Market",  lat:22.3205,lng:73.1851, zone:"Central", fill:82, history:[50,60,68,75,82], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 12", reportSource:"system"},
  {id:3,  name:"Fatehgunj Road",     lat:22.3302,lng:73.1887, zone:"North",   fill:35, history:[45,40,38,36,35], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 14", reportSource:"system"},
  {id:4,  name:"Railway Station",    lat:22.3167,lng:73.1924, zone:"Central", fill:91, history:[60,70,78,85,91], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 11", reportSource:"system"},
  {id:5,  name:"Manjalpur Cross",    lat:22.2763,lng:73.1892, zone:"South",   fill:55, history:[30,38,44,50,55], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 14", reportSource:"system"},
  {id:6,  name:"Gotri Road",         lat:22.3382,lng:73.1654, zone:"North",   fill:68, history:[40,48,55,62,68], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 13", reportSource:"system"},
  {id:7,  name:"Khanderao Market",   lat:22.3072,lng:73.1850, zone:"Central", fill:77, history:[45,55,63,70,77], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 12", reportSource:"system"},
  {id:8,  name:"Productivity Rd",    lat:22.3245,lng:73.1600, zone:"North",   fill:22, history:[40,35,30,26,22], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 15", reportSource:"system"},
  {id:9,  name:"Waghodia Road",      lat:22.3015,lng:73.2050, zone:"East",    fill:88, history:[55,65,74,82,88], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 12", reportSource:"system"},
  {id:10, name:"Old Padra Road",     lat:22.2920,lng:73.1755, zone:"South",   fill:62, history:[35,42,50,57,62], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 13", reportSource:"system"},
  {id:11, name:"Harni Road",         lat:22.3445,lng:73.2012, zone:"East",    fill:41, history:[50,47,44,43,41], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 14", reportSource:"system"},
  {id:12, name:"Sama Road",          lat:22.3350,lng:73.2100, zone:"East",    fill:73, history:[40,50,58,66,73], predictedCycleDays:null, cycleConfidence:"No data", nextDueDate:null, lastCollected:"Mar 13", reportSource:"system"},
];

async function seed() {
  console.log("Seeding bins collection...");
  for (const bin of bins) {
    await setDoc(doc(db, "bins", String(bin.id)), bin);
    console.log(`Seeded bin ${bin.id}: ${bin.name}`);
  }
  console.log("Seeding complete!");
  process.exit(0);
}

seed().catch(err => {
  console.error("Error seeding bins:", err);
  process.exit(1);
});
