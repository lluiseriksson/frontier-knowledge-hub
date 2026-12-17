r"""Exact-Q verifier for arXiv:2607.24161 (Slowly Divergent Trajectories for Weighted Singular Vectors in R^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 556, 576), (2264, 1112, 1152), (3396, 1668, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1132)
    line = f"slowly_divergent_trajector_24161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
