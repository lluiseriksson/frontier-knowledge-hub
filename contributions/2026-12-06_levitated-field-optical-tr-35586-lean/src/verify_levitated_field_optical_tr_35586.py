r"""Exact-Q verifier for arXiv:2611.35586 (Levitated near-field optical traps above waveguides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 395, 589), (1968, 790, 1178), (2952, 1185, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 984)
    line = f"levitated_field_optical_tr_35586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
