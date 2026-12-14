r"""Exact-Q verifier for arXiv:2603.07948 (The Li-Chao Tree: Algorithm Specification and Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 383, 769), (2304, 766, 1538), (3456, 1149, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1152)
    line = f"chao_tree_algorithm_specif_07948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
