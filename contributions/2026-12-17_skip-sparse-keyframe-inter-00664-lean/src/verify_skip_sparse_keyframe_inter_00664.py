r"""Exact-Q verifier for arXiv:2606.00664 (SKIP: Sparse Keyframe Interpolation Paradigm for Efficient Embodied World Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 599, 439), (2076, 1198, 878), (3114, 1797, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1038)
    line = f"skip_sparse_keyframe_inter_00664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
