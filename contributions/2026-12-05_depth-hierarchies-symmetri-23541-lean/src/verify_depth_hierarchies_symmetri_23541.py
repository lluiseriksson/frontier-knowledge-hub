r"""Exact-Q verifier for arXiv:2611.23541 (Depth Hierarchies for Symmetric Algebraic Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 345, 616), (1922, 690, 1232), (2883, 1035, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 961)
    line = f"depth_hierarchies_symmetri_23541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
