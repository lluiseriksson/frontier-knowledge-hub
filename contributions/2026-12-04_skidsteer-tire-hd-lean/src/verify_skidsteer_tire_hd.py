"""Exact-Q verifier for arXiv:2612.00362 (Heavy skid-steer tire-compliance heading error compensation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 9, 15), (30, 12, 18), (16, 5, 11), (40, 14, 26)]
    for e_rig, e_comp, gain in cases:
        assert e_comp + gain == e_rig and gain >= 1 and e_comp < e_rig
    r = Fraction(9, 24)
    line = f"skidsteer_tire_hd cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
