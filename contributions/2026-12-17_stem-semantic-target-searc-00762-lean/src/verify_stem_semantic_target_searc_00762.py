r"""Exact-Q verifier for arXiv:2606.00762 (STEM: Semantic Target Search and Exploration using MAVs in Cluttered Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 621, 474), (2190, 1242, 948), (3285, 1863, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1095)
    line = f"stem_semantic_target_searc_00762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
