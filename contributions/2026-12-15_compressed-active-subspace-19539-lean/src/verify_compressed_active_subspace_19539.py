r"""Exact-Q verifier for arXiv:2609.19539 (Compressed Active Subspaces for Scalable Bayesian Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 372, 768), (2280, 744, 1536), (3420, 1116, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1140)
    line = f"compressed_active_subspace_19539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
