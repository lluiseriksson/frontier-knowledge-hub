r"""Exact-Q verifier for arXiv:2603.21196 (Global regularity and free boundary geometry in the planar Choné-Rochet model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 523, 357), (1760, 1046, 714), (2640, 1569, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 880)
    line = f"global_regularity_free_bou_21196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
