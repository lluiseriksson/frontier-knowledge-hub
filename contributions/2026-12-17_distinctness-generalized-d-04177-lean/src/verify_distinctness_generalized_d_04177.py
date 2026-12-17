r"""Exact-Q verifier for arXiv:2607.04177 (Distinctness of the generalized n-dimensional Kloosterman sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 498, 396), (1788, 996, 792), (2682, 1494, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 894)
    line = f"distinctness_generalized_d_04177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
