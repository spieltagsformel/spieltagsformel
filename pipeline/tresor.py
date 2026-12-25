"""Verschlüsselte Ablage der Durchschnittsquoten für das 100-€-Experiment.

Die Abrechnung braucht die durchschnittliche Marktquote kurz vor Anpfiff (VERGLEICHSMASSSTAEBE.md, 5).
Quoten dürfen wir aber nicht weitergeben, und wir wollen sie auch nicht neben Spielen zeigen.
Deshalb liegen sie nur verschlüsselt im Repository: data/experiment/<saison>/quoten-<nr>.enc.
Der Schlüssel steht ausschließlich im GitHub-Secret EXPERIMENT_SCHLUESSEL und nie im Code.
Öffentlich werden nur Kontostände und Summen.
"""
import json
import os

UMGEBUNG = "EXPERIMENT_SCHLUESSEL"


def _fernet(schluessel=None):
    """Aus einer beliebigen Passphrase (mind. 20 Zeichen, z. B. aus dem Passwort-Manager) wird per SHA-256
    der eigentliche Schlüssel abgeleitet. So muss niemand einen Schlüssel im Spezialformat erzeugen."""
    import base64
    import hashlib
    from cryptography.fernet import Fernet
    s = schluessel or os.environ.get(UMGEBUNG, "")
    if not s:
        return None
    roh = s.encode("utf-8") if isinstance(s, str) else s
    if len(roh) < 20:
        raise ValueError(f"{UMGEBUNG} ist zu kurz (mindestens 20 Zeichen)")
    return Fernet(base64.urlsafe_b64encode(hashlib.sha256(roh).digest()))


def pfad(saison_txt, spieltag, wurzel="."):
    return os.path.join(wurzel, "data", "experiment", saison_txt, f"quoten-{spieltag:02d}.enc")


def lesen(datei, schluessel=None):
    """Entschlüsselte Quoten {spiel_id (str): {heim, remis, gast, abruf}} oder {} wenn keine Datei."""
    f = _fernet(schluessel)
    if f is None:
        raise ValueError(f"{UMGEBUNG} fehlt")
    if not os.path.exists(datei):
        return {}
    with open(datei, "rb") as fh:
        return json.loads(f.decrypt(fh.read()).decode("utf-8"))


def schreiben(datei, quoten, schluessel=None):
    f = _fernet(schluessel)
    if f is None:
        raise ValueError(f"{UMGEBUNG} fehlt")
    os.makedirs(os.path.dirname(datei), exist_ok=True)
    with open(datei, "wb") as fh:
        fh.write(f.encrypt(json.dumps(quoten, sort_keys=True).encode("utf-8")))


def verfuegbar():
    return bool(os.environ.get(UMGEBUNG))
