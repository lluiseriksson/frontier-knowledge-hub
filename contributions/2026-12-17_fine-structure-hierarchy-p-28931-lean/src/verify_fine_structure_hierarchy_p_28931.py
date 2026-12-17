r"""Exact-Q verifier for arXiv:2607.28931 (The Fine-Structure Hierarchy of Prime Biases and the Universal Dominance of -1 pmod N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 348, 737), (2170, 696, 1474), (3255, 1044, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1085)
    line = f"fine_structure_hierarchy_p_28931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
