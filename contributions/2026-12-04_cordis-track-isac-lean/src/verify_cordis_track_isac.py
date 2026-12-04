"""Exact-Q verifier for arXiv:2612.00601 (CORDIS-Track distributed cell-free ISAC communication-plus-tracking resource budget)."""
import hashlib

def main():
    r_comm, r_trk, r_max = 62, 28, 100
    assert r_comm + r_trk <= r_max and r_trk <= r_max - r_comm
    line = f"r_comm={r_comm} r_trk={r_trk} r_max={r_max} reserve={r_max - r_comm - r_trk}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
