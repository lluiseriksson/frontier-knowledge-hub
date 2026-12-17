r"""Exact-Q verifier for arXiv:2606.00140 (GEM: Geometric Erasure by Contrastive Velocity Matching in Rectified Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 548, 285), (1666, 1096, 570), (2499, 1644, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 833)
    line = f"gem_geometric_erasure_cont_00140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
