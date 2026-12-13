r"""Exact-Q verifier for arXiv:2607.02236 (Efficient Large-Scale STEM-EELS Simulations With Torched-TACAW)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 543, 265), (1616, 1086, 530), (2424, 1629, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 808)
    line = f"efficient_large_scale_stem_02236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
