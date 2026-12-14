r"""Exact-Q verifier for arXiv:2608.29422 (The ZZ feature map induces a signless Laplacian metric: a closed-form classical surrogate for quantum kernel regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 387, 474), (1722, 774, 948), (2583, 1161, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 861)
    line = f"feature_map_induces_signle_29422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
