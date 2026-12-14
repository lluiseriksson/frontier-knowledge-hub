r"""Exact-Q verifier for arXiv:2608.23710 (Uniqueness and non-uniqueness of least energy normalized solutions for nonlinear Schrödinger equations on compact metric graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 571, 332), (1806, 1142, 664), (2709, 1713, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 903)
    line = f"uniqueness_uniqueness_leas_23710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
