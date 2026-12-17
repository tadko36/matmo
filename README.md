# Matix – matematyka dla podstawówki

Aplikacja do nauki matematyki dla klas 1–8: codzienna ścieżka ok. 300 lekcji na cały rok szkolny, ćwiczenia z wybranego działu i tematu, działania pisemne „pod kreską”, wyjaśnienia i podpowiedzi.

Działa w przeglądarce, można ją zainstalować na telefonie i działa bez internetu.

## Instalacja na telefonie
- **Android (Chrome):** otwórz stronę → menu ⋮ → *Zainstaluj aplikację* / *Dodaj do ekranu głównego*.
- **iPhone / iPad (Safari):** otwórz stronę → *Udostępnij* → *Do ekranu początkowego*.

## Postępy
Postępy zapisują się na urządzeniu. Są dwa sposoby, żeby mieć je na kilku urządzeniach:
- **Konto Matix** (*Postępy → Konto Matix*) – logowanie przez Google albo e-mailem, postępy synchronizują się same. Wymaga skonfigurowania Firebase (niżej).
- **Przeniesienie kodem QR / linkiem** (*Postępy → Przenieś na inne urządzenie*) – działa zawsze, bez konta.

## Konto i synchronizacja (Firebase)
1. Utwórz projekt na https://console.firebase.google.com (darmowy plan Spark wystarczy).
2. *Build → Authentication → Get started* → włącz **Email/Password** i **Google**.
   W *Settings → Authorized domains* dodaj domenę strony (np. `tadko36.github.io`).
3. *Build → Firestore Database → Create database* (tryb produkcyjny), a w zakładce *Rules* wklej:
   ```
   rules_version = '2';
   service cloud.firestore {
     match /databases/{database}/documents {
       match /users/{uid} {
         allow read, write: if request.auth != null && request.auth.uid == uid;
       }
     }
   }
   ```
4. *Project settings → Your apps → Web (</>)* → zarejestruj aplikację i skopiuj obiekt `firebaseConfig`
   do pliku `firebase-config.js` (`window.MATIX_FIREBASE = { ... };`).
5. Podbij numer wersji `V` w `sw.js`.

Pliki w `fb/` to biblioteka Firebase (licencja Apache 2.0).

## Publikacja (GitHub Pages)
Settings → Pages → *Deploy from a branch* → gałąź `main`, folder `/ (root)`.

Po zmianie `index.html` podbij numer wersji `V` w `sw.js`, żeby telefony pobrały nową wersję.
