
import sys
import json
import re
import argparse

from arsenal.web.client import cere

# A6 - Optiuni din terminal
p = argparse.ArgumentParser()
p.add_argument("tinta")
p.add_argument("--wordlist", default=None)
a = p.parse_args()

tinta = a.tinta.rstrip("/")

# A1 - Prima cerere si fingerprinting
r = cere(tinta)

print("Cod HTTP:", r.status_code)

server = r.headers.get("Server")
print("Server:", server)
print("X-Powered-By:", r.headers.get("X-Powered-By"))

# A2 - Citirea robots.txt
r = cere(tinta + "/robots.txt")

disallow = []

if r.status_code == 200:
    print("\nContinut robots.txt:")
    print(r.text)

    disallow = [
        linie.strip()
        for linie in r.text.splitlines()
        if "Disallow:" in linie
    ]

    print("\nLinii Disallow:", disallow)
else:
    print("\nrobots.txt nu a fost gasit.")

# A3 - Descoperirea directoarelor
cuvinte = [
    "admin", "login", "backup", "config",
    "test", "uploads", "phpmyadmin"
]

if a.wordlist:
    with open(a.wordlist, "r", encoding="utf-8") as f:
        cuvinte = [
            linie.strip()
            for linie in f
            if linie.strip()
        ]

gasite = []

print("\nVerificare directoare:")

for c in cuvinte:
    r = cere(tinta + "/" + c)

    if r.status_code == 200:
        gasite.append(c)
        print("Gasit:", c)

    elif r.status_code == 403:
        print("Interzis (interesant):", c)

print("Directoare gasite:", gasite)

# A4 - Extragerea linkurilor cu regex
r = cere(tinta + "/")

linkuri = re.findall(r'href="([^"]+)"', r.text)

print("\nLinkuri identificate:")
print(set(linkuri))

# A7 - Salvarea fisei JSON
fisa = {
    "tinta": tinta,
    "server": server,
    "disallow": disallow,
    "directoare": gasite,
    "linkuri": list(set(linkuri))
}

with open("arsenal/web/fisa.json", "w", encoding="utf-8") as f:
    json.dump(fisa, f, indent=2, ensure_ascii=False)

print("\nFisa salvata:", fisa)
