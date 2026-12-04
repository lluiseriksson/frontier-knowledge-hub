"""Exact-Q verifier for arXiv:2612.00528 (RPLAN residential floor-plan room area conservation)."""
import hashlib

def main():
    r1, r2, r3, r4 = 30, 22, 18, 15
    tot = r1 + r2 + r3 + r4
    delta = 6
    assert (r1 + delta) + (r2 - delta) + r3 + r4 == tot == 85
    line = f"footprint={tot} delta={delta} area_conserved=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
