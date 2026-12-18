"""note-cli"""
import sys

# --- Befehle ---
def add(text): ...   # speichert unter .notes/db/<hash>
def list_notes(): ...   # listet alle Notizen
def delete(h): ...   # loescht .notes/db/<hash>
