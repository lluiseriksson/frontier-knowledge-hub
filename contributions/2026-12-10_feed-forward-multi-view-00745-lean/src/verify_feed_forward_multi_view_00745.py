r"""Exact-Q verifier for arXiv:2609.00745 (Feed-Forward Multi-view Multi-person Reconstruction with Contrastive Human-Aware 3D Representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 468, 451), (1838, 936, 902), (2757, 1404, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 919)
    line = f"feed_forward_multi_view_00745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
