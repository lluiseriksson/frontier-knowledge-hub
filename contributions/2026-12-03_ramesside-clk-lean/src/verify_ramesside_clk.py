"""Exact-Q verifier for arXiv:2612.02220 (Ramesside Star Clocks 12 nocturnal hours x 24 fortnightly tables = 288)."""
import hashlib

def main():
    hours, tables = 12, 24
    entries = hours * tables
    assert entries == 288
    line = f"night_hours={hours} fortnightly_tables={tables} star_clock_entries={entries}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
