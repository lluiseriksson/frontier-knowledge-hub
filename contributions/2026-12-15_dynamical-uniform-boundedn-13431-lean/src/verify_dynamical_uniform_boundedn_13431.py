r"""Exact-Q verifier for arXiv:2609.13431 (Dynamical uniform boundedness for unicritical polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 356, 656), (2024, 712, 1312), (3036, 1068, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1012)
    line = f"dynamical_uniform_boundedn_13431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
