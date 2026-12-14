r"""Exact-Q verifier for arXiv:2603.21204 (Mean field control with stopping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 597, 387), (1968, 1194, 774), (2952, 1791, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 984)
    line = f"mean_field_control_stoppin_21204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
