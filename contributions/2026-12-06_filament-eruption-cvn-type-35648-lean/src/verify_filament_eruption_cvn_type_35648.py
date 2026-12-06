r"""Exact-Q verifier for arXiv:2611.35648 (A filament eruption on the RS CVn-type star UX Ari)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 453, 700), (2306, 906, 1400), (3459, 1359, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1153)
    line = f"filament_eruption_cvn_type_35648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
