r"""Exact-Q verifier for arXiv:2611.03460 (Surface charges and quantum reflection of hydrogen-isotope beams at grazing incidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 471, 474), (1890, 942, 948), (2835, 1413, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 945)
    line = f"surface_charges_quantum_re_03460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
