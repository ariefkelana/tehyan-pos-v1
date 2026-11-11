import { initializeApp } from "firebase/app";
import { getFirestore } from "firebase/firestore";
import { getAuth } from "firebase/auth";

const firebaseConfig = {
  apiKey: import.meta.env.VITE_FIREBASE_API_KEY || "AIzaSyBJWcsBpWWY0MrxTpG0kNoiOC5L40nltxM",
  authDomain: import.meta.env.VITE_FIREBASE_AUTH_DOMAIN || "tehyan-depok.firebaseapp.com",
  projectId: import.meta.env.VITE_FIREBASE_PROJECT_ID || "tehyan-depok",
  storageBucket: import.meta.env.VITE_FIREBASE_STORAGE_BUCKET || "tehyan-depok.firebasestorage.app",
  messagingSenderId: import.meta.env.VITE_FIREBASE_MESSAGING_SENDER_ID || "712782568316",
  appId: import.meta.env.VITE_FIREBASE_APP_ID || "1:712782568316:web:a82799e4210a31647a62f9"
};

const app = initializeApp(firebaseConfig);
export const db = getFirestore(app);
export const auth = getAuth(app);
