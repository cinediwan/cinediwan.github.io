// Cine Diwan — accounts (Firebase Auth + Firestore)
// Staged build. The config below is filled once the Firebase project exists.
import { initializeApp } from 'https://www.gstatic.com/firebasejs/11.0.2/firebase-app.js';
import {
  getAuth, createUserWithEmailAndPassword, signInWithEmailAndPassword, sendEmailVerification,
  signOut, onAuthStateChanged, updateProfile, sendPasswordResetEmail
} from 'https://www.gstatic.com/firebasejs/11.0.2/firebase-auth.js';
import {
  getFirestore, doc, setDoc, getDoc, deleteDoc, collection, addDoc, query, where, getDocs, updateDoc, writeBatch,
  serverTimestamp
} from 'https://www.gstatic.com/firebasejs/11.0.2/firebase-firestore.js';

const CFG = {
  apiKey: 'AIzaSyCa9dZB5QAqeJZFuztyw3broFa7OGmDlZQ',
  authDomain: 'cinediwan-e4356.firebaseapp.com',
  projectId: 'cinediwan-e4356',
  storageBucket: 'cinediwan-e4356.firebasestorage.app',
  messagingSenderId: '445248599608',
  appId: '1:445248599608:web:ab36076496972c154458cd'
};
const ADMIN_UIDS = ['vwb0hXmP86NNiL0dzzzxoeiNQyC3']; // the owner's account

const app = initializeApp(CFG);
const auth = getAuth(app);
const db = getFirestore(app);

const errAr = (code) => ({
  'auth/email-already-in-use': 'البريد ده مسجل عندنا بالفعل. جرّب تسجيل الدخول.',
  'auth/invalid-email': 'صيغة البريد الإلكتروني غير صحيحة.',
  'auth/weak-password': 'كلمة السر ضعيفة. لازم 8 حروف على الأقل.',
  'auth/user-not-found': 'مفيش حساب بالبريد ده.',
  'auth/wrong-password': 'كلمة السر غلط.',
  'auth/invalid-credential': 'البريد أو كلمة السر غلط.',
  'auth/too-many-requests': 'محاولات كتير. استنى شوية وجرّب تاني.',
  'auth/blocked': 'الحساب موقوف.',
  'auth/network-request-failed': 'مشكلة في الاتصال. جرّب تاني.'
}[code] || 'حصل خطأ غير متوقع. جرّب تاني.');

function waitUser() { return new Promise(res => { const un = onAuthStateChanged(auth, u => { un(); res(u); }); }); }

async function signUp({ name, email, password, mobile }) {
  const cred = await createUserWithEmailAndPassword(auth, email, password);
  await updateProfile(cred.user, { displayName: name });
  await setDoc(doc(db, 'users', cred.user.uid), {
    name, email, mobile: String(mobile || '').trim(), createdAt: serverTimestamp(), emailVerified: false
  });
  let verification = 'unknown';
  try {
    verification = await Promise.race([
      sendEmailVerification(cred.user).then(function () { return 'sent'; }).catch(function () { return 'failed'; }),
      new Promise(function (r) { setTimeout(function () { r('unknown'); }, 8000); })
    ]);
  } catch (e) { verification = 'failed'; }
  return { user: cred.user, verification: verification };
}
async function isBlocked(u) { try { return (await getDoc(doc(db, 'blocked', u.uid))).exists(); } catch (e) { return false; } }
async function signIn(email, password) {
  const u = (await signInWithEmailAndPassword(auth, email, password)).user;
  if (await isBlocked(u)) { await signOut(auth); const e = new Error('blocked'); e.code = 'auth/blocked'; throw e; }
  return u;
}
async function signOutUser() { return signOut(auth); }
async function resendVerification() {
  const u = auth.currentUser; if (!u) throw new Error('NOT_SIGNED_IN');
  try {
    return await Promise.race([
      sendEmailVerification(u).then(function () { return 'sent'; }).catch(function () { return 'failed'; }),
      new Promise(function (r) { setTimeout(function () { r('unknown'); }, 8000); })
    ]);
  } catch (e) { return 'failed'; }
}
async function resetPassword(email) { return sendPasswordResetEmail(auth, email); }
async function reloadUser() { const u = auth.currentUser; if (u) await u.reload(); return auth.currentUser; }
async function myProfile() { const u = auth.currentUser; if (!u) return null; const s = await getDoc(doc(db, 'users', u.uid)); return s.exists() ? s.data() : null; }

async function submitRequest({ type, pageId, pageName, payload }) {
  const u = auth.currentUser;
  if (!u) throw new Error('NOT_SIGNED_IN');
  if (!u.emailVerified) throw new Error('EMAIL_NOT_VERIFIED');
  await u.getIdToken(true); // refresh so the token carries email_verified
  const prof = await myProfile();
  const dup=await getDocs(query(collection(db,'requests'),where('userId','==',u.uid),where('status','==','pending')));if(!dup.empty)throw new Error('DUPLICATE_PENDING');const id = doc(collection(db, 'requests')).id;
  const data = {
    userId: u.uid, email: u.email, name: (prof && prof.name) || u.displayName || '',
    type, pageId: pageId || '', pageName: pageName || '',
    payload: payload || {}, status: 'pending', createdAt: serverTimestamp()
  };
  const b = writeBatch(db);
  b.set(doc(db, 'requests', id), data);
  b.set(doc(db, 'queue', id), data);
  await b.commit();
  return id;
}
async function myRequests() {
  const u = auth.currentUser; if (!u) return [];
  const q = query(collection(db, 'requests'), where('userId', '==', u.uid));
  const s = await getDocs(q); return s.docs.map(d => ({ id: d.id, ...d.data() }));
}
async function pendingRequests() {
  const u = auth.currentUser;
  if (!u || ADMIN_UIDS.indexOf(u.uid) < 0) throw new Error('NOT_ADMIN');
  await u.getIdToken(true);
  const q = query(collection(db, 'queue'), where('status', '==', 'pending'));
  const s = await getDocs(q); return s.docs.map(d => ({ id: d.id, ...d.data() }));
}
function makeThumb(src) {
  return new Promise(res => {
    const im = new Image();
    im.onload = () => {
      try {
        const c = document.createElement('canvas'); c.width = 96; c.height = 128;
        const x = c.getContext('2d');
        const sc = Math.max(96 / im.width, 128 / im.height);
        const w = im.width * sc, h = im.height * sc;
        x.drawImage(im, (96 - w) / 2, (128 - h) / 2, w, h);
        res(c.toDataURL('image/jpeg', 0.72));
      } catch (e) { res(''); }
    };
    im.onerror = () => res('');
    im.src = src;
  });
}
async function publishMaker(r) {
  const u = auth.currentUser;
  if (!u || ADMIN_UIDS.indexOf(u.uid) < 0) throw new Error('NOT_ADMIN');
  const pl = r.payload || {};
  const ph = (pl.photo && String(pl.photo).indexOf('data:image/') === 0) ? pl.photo : '';
  const thumb = ph ? await makeThumb(ph) : '';
  const clean = {
    name: String(r.name || ''), en: String(pl.en || ''), dept: String(pl.dept || ''),
    role: String(pl.role || ''), years: String(pl.years || ''), works: String(pl.works || ''),
    link: String(pl.link || ''), source: String(pl.source || ''), type: String(r.type || ''),
    pageId: String(r.pageId || ''), pageName: String(r.pageName || ''), reqId: String(r.id || ''),
    thumb: thumb, publishedAt: serverTimestamp()
  };
  await setDoc(doc(db, 'makers', r.id), clean);
  if (ph) await setDoc(doc(db, 'makerPhotos', r.id), { photo: ph, at: serverTimestamp() });
  return r.id;
}
async function unpublishMaker(id) {
  const u = auth.currentUser;
  if (!u || ADMIN_UIDS.indexOf(u.uid) < 0) throw new Error('NOT_ADMIN');
  try { await deleteDoc(doc(db, 'makers', id)); } catch (e) {}
  try { await deleteDoc(doc(db, 'makerPhotos', id)); } catch (e) {}
}
async function processedRequests() {
  const u = auth.currentUser;
  if (!u || ADMIN_UIDS.indexOf(u.uid) < 0) throw new Error('NOT_ADMIN');
  const q = query(collection(db, 'queue'), where('status', 'in', ['approved', 'rejected']));
  const s = await getDocs(q); return s.docs.map(d => ({ id: d.id, ...d.data() }));
}
async function setRequestStatus(id, status) {
  const u = auth.currentUser;
  if (!u || ADMIN_UIDS.indexOf(u.uid) < 0) throw new Error('NOT_ADMIN');
  await u.getIdToken(true);
  const b = writeBatch(db);
  b.update(doc(db, 'queue', id), { status, reviewedAt: serverTimestamp(), reviewedBy: u.uid });
  b.update(doc(db, 'requests', id), { status, reviewedAt: serverTimestamp(), reviewedBy: u.uid });
  return b.commit();
}
const isAdmin = (u) => !!u && ADMIN_UIDS.indexOf(u.uid) >= 0;
async function pendingCount() {
  const u = auth.currentUser;
  if (!u || ADMIN_UIDS.indexOf(u.uid) < 0) return 0;
  const q = query(collection(db, 'queue'), where('status', '==', 'pending'));
  const s = await getDocs(q); return s.size;
}
function paintBadge(n) {
  const links = document.querySelectorAll('a[href="pending.html"]');
  links.forEach(a => {
    let b = a.querySelector('.cd-badge');
    if (!b) { b = document.createElement('span'); b.className = 'cd-badge'; a.appendChild(b); }
    b.textContent = n > 0 ? ' (' + n + ')' : '';
    b.style.cssText = 'font-size:11px;font-weight:600;color:#7a1f2b;margin-inline-start:4px';
  });
}
let badgeTimer = null;
async function refreshBadge() {
  const u = auth.currentUser;
  if (!u || ADMIN_UIDS.indexOf(u.uid) < 0) { paintBadge(0); if (badgeTimer) { clearInterval(badgeTimer); badgeTimer = null; } return; }
  try { paintBadge(await pendingCount()); } catch (e) {}
  if (!badgeTimer) badgeTimer = setInterval(async () => { try { paintBadge(await pendingCount()); } catch (e) {} }, 60000);
}
auth.onAuthStateChanged(() => { setTimeout(refreshBadge, 300); });

const OWNER_EMAIL = 'redaezawy@gmail.com';
async function adminFindAccounts(term) {
  const u = auth.currentUser;
  if (!u || ADMIN_UIDS.indexOf(u.uid) < 0) throw new Error('NOT_ADMIN');
  const s = (term || '').trim().toLowerCase();
  if (s.length < 2) return [];
  const all = await getDocs(collection(db, 'users'));
  const bl = await getDocs(collection(db, 'blocked'));
  const blocked = new Set(bl.docs.map(d => d.id));
  return all.docs.map(d => ({ uid: d.id, ...d.data() }))
    .filter(x => ((x.name || '') + ' ' + (x.email || '')).toLowerCase().indexOf(s) >= 0)
    .map(x => ({ uid: x.uid, name: x.name || '', email: x.email || '', blocked: blocked.has(x.uid),
      protectedAcct: ADMIN_UIDS.indexOf(x.uid) >= 0 || (x.email || '').toLowerCase() === OWNER_EMAIL }));
}
async function adminAccountPreview(uid) {
  const u = auth.currentUser;
  if (!u || ADMIN_UIDS.indexOf(u.uid) < 0) throw new Error('NOT_ADMIN');
  const s = await getDocs(query(collection(db, 'queue'), where('userId', '==', uid)));
  const reqs = [];
  for (const d of s.docs) {
    let published = false;
    try { published = (await getDoc(doc(db, 'makers', d.id))).exists(); } catch (e) {}
    reqs.push({ id: d.id, status: d.data().status || '', type: d.data().type || '', published });
  }
  return reqs;
}
async function adminDeleteAccount(uid, opts) {
  const keepPage = !!(opts && opts.keepPage);
  const u = auth.currentUser;
  if (!u || ADMIN_UIDS.indexOf(u.uid) < 0) throw new Error('NOT_ADMIN');
  if (ADMIN_UIDS.indexOf(uid) >= 0) throw new Error('PROTECTED');
  const prof = await getDoc(doc(db, 'users', uid));
  const pd = prof.exists() ? prof.data() : {};
  if ((pd.email || '').toLowerCase() === OWNER_EMAIL) throw new Error('PROTECTED');
  const s = await getDocs(query(collection(db, 'queue'), where('userId', '==', uid)));
  for (const d of s.docs) { if ((d.data().email || '').toLowerCase() === OWNER_EMAIL) throw new Error('PROTECTED'); }
  await setDoc(doc(db, 'blocked', uid), { email: pd.email || '', name: pd.name || '', blockedAt: serverTimestamp(), blockedBy: u.uid });
  let removed = 0;
  for (const d of s.docs) {
    if (!keepPage) {
      try { await deleteDoc(doc(db, 'makers', d.id)); } catch (e) {}
      try { await deleteDoc(doc(db, 'makerPhotos', d.id)); } catch (e) {}
    }
    try { await deleteDoc(doc(db, 'requests', d.id)); } catch (e) {}
    await deleteDoc(doc(db, 'queue', d.id));
    removed++;
  }
  try { await deleteDoc(doc(db, 'users', uid)); } catch (e) {}
  return removed;
}
async function adminUnblock(uid) {
  const u = auth.currentUser;
  if (!u || ADMIN_UIDS.indexOf(u.uid) < 0) throw new Error('NOT_ADMIN');
  await deleteDoc(doc(db, 'blocked', uid));
}
async function cancelMyRequest(id) {
  const u = auth.currentUser;
  if (!u) throw new Error('NOT_SIGNED_IN');
  await u.getIdToken(true);
  const ref = doc(db, 'requests', id);
  const s = await getDoc(ref);
  if (!s.exists()) throw new Error('NOT_FOUND');
  const d = s.data();
  if (d.userId !== u.uid) throw new Error('NOT_OWNER');
  if ((d.status || 'pending') !== 'pending') throw new Error('NOT_PENDING');
  const b = writeBatch(db);
  b.delete(doc(db, 'queue', id));
  b.delete(doc(db, 'requests', id));
  await b.commit();
  return true;
}
async function adminDeleteRequest(id) {
  const u = auth.currentUser;
  if (!u || ADMIN_UIDS.indexOf(u.uid) < 0) throw new Error('NOT_ADMIN');
  await u.getIdToken(true);
  const b = writeBatch(db);
  b.delete(doc(db, 'queue', id));
  b.delete(doc(db, 'requests', id));
  await b.commit();
  return true;
}
auth.onAuthStateChanged(async (u) => {
  if (!u || ADMIN_UIDS.indexOf(u.uid) >= 0) return;
  if (await isBlocked(u)) {
    await signOut(auth);
    const b = document.createElement('div');
    b.textContent = 'الحساب موقوف.';
    b.style.cssText = 'position:fixed;top:0;left:0;right:0;z-index:9999;background:#7a1f2b;color:#f5f0e6;padding:12px;text-align:center';
    document.body.appendChild(b);
  }
});

window.CD = { adminFindAccounts, adminAccountPreview, adminDeleteAccount, adminUnblock, isBlocked, auth, db, CFG, ADMIN_UIDS, errAr, waitUser, signUp, signIn, signOutUser, resendVerification, resetPassword, processedRequests, publishMaker, unpublishMaker, reloadUser, myProfile, submitRequest, myRequests, pendingRequests, setRequestStatus, cancelMyRequest, adminDeleteRequest, isAdmin, pendingCount, refreshBadge };

