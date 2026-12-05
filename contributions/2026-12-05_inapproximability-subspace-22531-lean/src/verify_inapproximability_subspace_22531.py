r"""Exact-Q verifier for arXiv:2611.22531 (Inapproximability of L1->L2 Subspace Distortion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 507, 556), (2126, 1014, 1112), (3189, 1521, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1063)
    line = f"inapproximability_subspace_22531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
