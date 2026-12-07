LABORATORUL 5 – Aplicația web: recon, conținut și exploatare

LUCRAREA A – RECON WEB

A1. Fingerprinting

Am trimis o cerere HTTP către https://example.com.

Rezultate:
Cod HTTP: 200
Server: cloudflare
X-Powered-By: None

A2. Verificarea fișierului robots.txt

Programul a verificat existența fișierului robots.txt.

Nu a fost identificat un răspuns HTTP 200.

A3. Descoperirea directoarelor

Am verificat directoarele folosind fișierul wordlist.txt.

În cadrul acestei verificări nu au fost identificate directoare cu răspuns HTTP 200 sau 403.

A4. Extragerea linkurilor

Am utilizat expresia regulată:

href="([^"]+)"

Nu au fost identificate linkuri care să corespundă expresiei în răspunsul primit.

A5. Client comun

Am creat clientul web arsenal/web/client.py, care conține funcțiile cere() și exista().

Am utilizat TIMEOUT = 10, preluat din arsenal/comun.py.

Pentru testarea DVWA am adăugat și funcția autentificare_dvwa(), care realizează autentificarea și păstrează sesiunea utilizatorului.

A6. Argparse

Programul acceptă adresa țintei ca parametru obligatoriu și parametrul opțional --wordlist pentru specificarea fișierului cu directoare.

A7. Fișa JSON și testele automate

Am salvat rezultatele analizei în fișierul arsenal/web/fisa.json.

Am creat teste automate pentru verificarea funcționalității programului.

Testele au fost executate cu pytest.

Rezultat:
2 teste executate cu succes (2 passed).

CONCLUZIE – LUCRAREA A

Am realizat o unealtă Python pentru analiza inițială a unei aplicații web. Programul permite identificarea informațiilor despre server, verificarea fișierului robots.txt, descoperirea directoarelor și extragerea linkurilor.

LUCRAREA B – TESTAREA VULNERABILITĂȚILOR ÎN DVWA

Mediul de testare: DVWA v1.0.7
Mașina virtuală: Metasploitable2
Adresa IP: 192.168.56.101
Server web identificat: Apache/2.2.8 (Ubuntu)
Nivelul de securitate DVWA: LOW

B1. SQL Injection – testare manuală

Am accesat modulul SQL Injection din aplicația DVWA și am introdus valoarea 1 în câmpul User ID.

Rezultatul obținut:

First Name: admin
Surname: admin

Aplicația a returnat informațiile utilizatorului cu ID-ul 1.

Analiza codului PHP

Am analizat codul sursă PHP al modulului SQL Injection din DVWA și am identificat următoarele aspecte:

1. Valoarea introdusă de utilizator este preluată prin $_GET['id'].
2. Nu există o validare corespunzătoare a valorii primite.
3. Interogarea SQL este construită prin introducerea directă a variabilei $id.
4. Interogarea este executată cu funcția mysql_query().

Interogarea SQL identificată:

SELECT first_name, last_name FROM users WHERE user_id = '$id'

Testarea vulnerabilității

Am introdus în câmpul User ID următoarea valoare:

' OR '1'='1

Rezultat: aplicația a returnat cinci înregistrări din tabelul users:

admin admin
Gordon Brown
Hack Me
Pablo Picasso
Bob Smith

Expresia '1'='1' este întotdeauna adevărată. Prin introducerea acesteia, condiția interogării SQL a fost modificată, iar aplicația a afișat toate cele cinci înregistrări.

Concluzie: testul manual confirmă existența vulnerabilității SQL Injection la nivelul de securitate LOW.

B2. Automatizarea testării SQL Injection

Am creat programul Python sqli.py pentru automatizarea testării vulnerabilității SQL Injection asupra aplicației DVWA.

Programul realizează următoarele operații:

1. Autentificarea în aplicația DVWA.
2. Transmiterea unei cereri normale către modulul SQL Injection.
3. Transmiterea unei cereri care conține o valoare de test SQL Injection.
4. Compararea lungimilor răspunsurilor primite de la server.

Rezultatele obținute:

Autentificare:
Cod HTTP: 200
Autentificare reușită.

Cerere normală:
Lungimea răspunsului: 4388 octeți.

Cerere de test:
Lungimea răspunsului: 4660 octeți.

Diferența dintre răspunsuri: 272 octeți.

Programul a identificat o diferență între lungimea răspunsului normal și cea a răspunsului obținut în urma testului SQL Injection.

B3. Testarea unei liste de payload-uri

Pentru extinderea testării, am utilizat trei valori de intrare (payload-uri):

1. 1' OR '1'='1
2. 1' OR 1=1-- -
3. 1' AND '1'='2

Rezultatele obținute:

Payload 1:
Lungimea răspunsului: 4660 octeți.
Răspuns diferit: posibil SQLi.

Payload 2:
Lungimea răspunsului: 4665 octeți.
Răspuns diferit: posibil SQLi.

Payload 3:
Lungimea răspunsului: 4333 octeți.
Nu s-a observat creșterea răspunsului.

S-au observat diferențe între lungimile răspunsurilor serverului. Aceste diferențe indică faptul că valorile introduse influențează comportamentul aplicației.

Compararea lungimilor reprezintă un indicator pentru identificarea unor posibile anomalii. Confirmarea vulnerabilității este susținută și de testul manual, în care aplicația a returnat cinci înregistrări în locul unei singure înregistrări.

B4. Testarea vulnerabilității Path Traversal / LFI

Am testat vulnerabilitatea Local File Inclusion (LFI) în modulul File Inclusion din aplicația DVWA, la nivelul de securitate LOW.

Programul Python a testat automat mai multe variante ale căii către fișierul /etc/passwd, utilizând între 4 și 8 secvențe ../.

Rezultatele obținute:

Varianta cu 4 secvențe ../:
Cod HTTP: 200
Lungimea răspunsului: 4716 octeți.
LFI nu a fost confirmat.

Varianta cu 5 secvențe ../:
Cod HTTP: 200
Lungimea răspunsului: 5674 octeți.
LFI confirmat.

Programul a identificat textul root: în răspunsul serverului și a afișat primele linii din fișierul /etc/passwd.

Concluzie: testul a demonstrat că aplicația permite accesarea unui fișier din sistemul de operare, în afara directorului aplicației web, la nivelul de securitate LOW.

MĂSURI DE APĂRARE ÎMPOTRIVA VULNERABILITĂȚILOR

Pentru prevenirea vulnerabilităților SQL Injection se recomandă utilizarea interogărilor SQL parametrizate, separând comenzile SQL de datele introduse de utilizator.

Pentru prevenirea vulnerabilităților LFI se recomandă validarea și restricționarea căilor de acces la fișiere, precum și verificarea pe server a tuturor datelor primite de la utilizator.

CONCLUZIA LUCRĂRII B

În cadrul acestei lucrări am realizat testarea manuală și automatizată a vulnerabilității SQL Injection în aplicația DVWA, la nivelul de securitate LOW.

Prin testarea manuală am demonstrat că introducerea unei expresii SQL poate modifica interogarea inițială și poate permite afișarea mai multor înregistrări din baza de date.

Prin intermediul programului Python am automatizat autentificarea, transmiterea cererilor HTTP și compararea lungimilor răspunsurilor serverului.

De asemenea, am testat vulnerabilitatea Local File Inclusion și am demonstrat posibilitatea accesării fișierului /etc/passwd la nivelul de securitate testat.

Am identificat importanța utilizării interogărilor parametrizate, a validării căilor de acces și a verificării datelor pe server pentru prevenirea vulnerabilităților web.

CONCLUZIA GENERALĂ A LABORATORULUI 5

În cadrul laboratorului am realizat două componente: analiza inițială a unei aplicații web prin intermediul unui instrument dezvoltat în Python și testarea vulnerabilităților web într-un mediu controlat, utilizând aplicația DVWA.

Am aplicat cunoștințele despre cereri HTTP, autentificare, analiza răspunsurilor serverului, automatizarea testelor și identificarea vulnerabilităților web.

Lucrarea mi-a permis să înțeleg atât modul în care pot fi identificate vulnerabilitățile unei aplicații web, cât și importanța aplicării măsurilor de securitate pentru prevenirea acestora.