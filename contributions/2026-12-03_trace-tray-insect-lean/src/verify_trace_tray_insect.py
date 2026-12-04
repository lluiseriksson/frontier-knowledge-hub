"""Exact-Q verifier for arXiv:2612.03718 (TRACE tray-level simultaneous insect digitization capture savings)."""
import hashlib

def main():
    trays, insects_per_tray = 12, 25
    indiv_scans = trays * insects_per_tray
    tray_scans = trays
    assert indiv_scans - tray_scans == trays * (insects_per_tray - 1) == 288
    line = f"trays={trays} per_tray={insects_per_tray} saved_scans={indiv_scans - tray_scans}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
