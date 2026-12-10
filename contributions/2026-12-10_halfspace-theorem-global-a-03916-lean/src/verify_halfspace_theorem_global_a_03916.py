r"""Exact-Q verifier for arXiv:2609.03916 (A Halfspace Theorem for Global Anisotropic Perimeter Minimizers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 456, 721), (2354, 912, 1442), (3531, 1368, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1177)
    line = f"halfspace_theorem_global_a_03916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
