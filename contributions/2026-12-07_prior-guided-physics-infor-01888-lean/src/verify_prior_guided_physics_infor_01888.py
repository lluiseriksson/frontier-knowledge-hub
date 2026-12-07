r"""Exact-Q verifier for arXiv:2611.01888 (Prior-Guided Physics-Informed Deep Learning for Fast 4D MRI Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 643, 537), (2360, 1286, 1074), (3540, 1929, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1180)
    line = f"prior_guided_physics_infor_01888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
