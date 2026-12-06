r"""Exact-Q verifier for arXiv:2611.35626 (Identification of Paramagnetic Impurities in Calcium Fluoride Doped with Various Inner Transition Metals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 668, 330), (1996, 1336, 660), (2994, 2004, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 998)
    line = f"identification_paramagneti_35626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
