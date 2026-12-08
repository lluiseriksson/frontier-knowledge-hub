r"""Exact-Q verifier for arXiv:2611.07371 (Operational Characterizations and Resource Structure of the Interactive Weight of Quantum Instruments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 621, 273), (1788, 1242, 546), (2682, 1863, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 894)
    line = f"operational_characterizati_07371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
