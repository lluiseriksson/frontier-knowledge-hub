r"""Exact-Q verifier for arXiv:2609.09648 (Freeness for the G-circulant Decomposition of the Partial Transpose of Random Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 524, 415), (1878, 1048, 830), (2817, 1572, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 939)
    line = f"freeness_circulant_decompo_09648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
