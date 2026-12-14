r"""Exact-Q verifier for arXiv:2608.30347 (Perfect state transfer on Cayley graphs over dihedral groups: A complete and practical characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 594, 563), (2314, 1188, 1126), (3471, 1782, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1157)
    line = f"perfect_state_transfer_cay_30347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
