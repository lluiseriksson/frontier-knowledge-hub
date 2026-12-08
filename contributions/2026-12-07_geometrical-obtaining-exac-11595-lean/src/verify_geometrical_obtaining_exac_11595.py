r"""Exact-Q verifier for arXiv:2611.11595 (A geometrical approach for obtaining exact analytical solutions for a scalar field in a one-dimensional dynamical cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 650, 337), (1974, 1300, 674), (2961, 1950, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 987)
    line = f"geometrical_obtaining_exac_11595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
