import { initializeApp } from "firebase/app";
import { getFirestore, doc, setDoc } from "firebase/firestore";
import { getAuth, signInWithEmailAndPassword } from "firebase/auth";
import { firebaseConfig } from "./firebase-config.js";

const app = initializeApp(firebaseConfig);
const db = getFirestore(app);
const auth = getAuth(app);

const adminPass = process.env.VMC_ADMIN_PASSWORD;
const driverPass = process.env.VMC_DRIVER_PASSWORD;

if (!adminPass || !driverPass) {
  console.error("Missing VMC_ADMIN_PASSWORD or VMC_DRIVER_PASSWORD environment variable.");
  process.exit(1);
}

const staffAndDrivers = [
  {
    email: "admin@vmc-demo.com",
    pass: adminPass,
    name: "VMC Municipal Staff (Admin)",
    phone: "9876500001",
    role: "staff"
  },
  {
    email: "driver1@vmc-demo.com",
    pass: driverPass,
    name: "Ramesh Patel (Driver 1)",
    phone: "9876500002",
    role: "driver"
  },
  {
    email: "driver2@vmc-demo.com",
    pass: driverPass,
    name: "Suresh Kumar (Driver 2)",
    phone: "9876500003",
    role: "driver"
  }
];

async function seedUsers() {
  console.log("Seeding users collection in Firestore...");
  for (const item of staffAndDrivers) {
    try {
      const userCred = await signInWithEmailAndPassword(auth, item.email, item.pass);
      const uid = userCred.user.uid;
      const userDoc = {
        uid: uid,
        email: item.email,
        name: item.name,
        phone: item.phone,
        role: item.role
      };
      await setDoc(doc(db, "users", uid), userDoc);
      console.log(`Seeded user doc /users/${uid} (${item.email}, role: ${item.role})`);
    } catch (err) {
      console.error(`Error for ${item.email}:`, err.message);
    }
  }
  console.log("Users seeding complete!");
  process.exit(0);
}

seedUsers().catch(err => {
  console.error("Fatal seed error:", err);
  process.exit(1);
});
