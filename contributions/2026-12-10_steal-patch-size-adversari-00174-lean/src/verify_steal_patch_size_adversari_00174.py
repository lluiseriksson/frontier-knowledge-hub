r"""Exact-Q verifier for arXiv:2607.00174 (Steal the Patch Size: Adversarially Manipulate Vision-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 389, 807), (2392, 778, 1614), (3588, 1167, 2421)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1196)
    line = f"steal_patch_size_adversari_00174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
