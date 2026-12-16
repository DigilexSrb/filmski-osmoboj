# Filmski osmoboj — trening kviz

Trening za „Filmski osmoboj" (Random pab kviz, Pivnica Portirnica): 8 kultnih domaćih filmova, za svaki po 30 pitanja podeljenih u 3 runde od po 10, od lakšeg (nivo 1) ka težem (nivo 10).

1. Montevideo, Bog te video!
2. Ko to tamo peva
3. Mrtav 'ladan
4. Lajanje na zvezde
5. Balkanski špijun
6. Kad porastem biću kengur
7. Maratonci trče počasni krug
8. Zona Zamfirova

## Načini igre
- **Upiši odgovor**: kucate odgovor, aplikacija proverava (prašta kvačice, padeže i sitne greške); ako je netačno, prikaže tačan odgovor.
- **Usmeno**: odgovarate naglas, otkrijete odgovor i sami označite da li ste znali.
- **Ponuđeni odgovori**: 4 ponuđena odgovora.
- **Veliki osmoboj**: simulacija celog kviza (8 × 10 pitanja, nasumično iz baze).
- **Ponovi greške**: samo pitanja koja niste znali.
- **Bubalica**: pregled svih pitanja i odgovora za učenje.
- Prekidač **Latinica / Ćirilica** u gornjem desnom uglu.

## Izmena pitanja
Pitanja su u `data/*.json`. Posle izmene pokrenite `python build.py`, koji ih spaja u `quiz-data.js`.

Posle svake izmene povećajte broj u `version.txt` i `APP_VERSION` u `index.html`, pa će se otvorene stranice same osvežiti.
