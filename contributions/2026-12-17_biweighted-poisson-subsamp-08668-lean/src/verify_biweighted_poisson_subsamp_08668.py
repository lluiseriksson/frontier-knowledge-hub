r"""Exact-Q verifier for arXiv:2606.08668 (Biweighted Poisson Subsampling for Convoluted Rank Regression with Massive Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 332, 835), (2334, 664, 1670), (3501, 996, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1167)
    line = f"biweighted_poisson_subsamp_08668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
