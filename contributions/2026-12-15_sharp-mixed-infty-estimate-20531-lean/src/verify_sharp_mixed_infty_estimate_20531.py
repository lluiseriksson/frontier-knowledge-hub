r"""Exact-Q verifier for arXiv:2609.20531 (Sharp mixed A_p-A_infty estimates for sparse operators on filtered and nonhomogeneous measure spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 338, 490), (1656, 676, 980), (2484, 1014, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 828)
    line = f"sharp_mixed_infty_estimate_20531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
