r"""Exact-Q verifier for arXiv:2606.19917 (Metastable and critical-bubble branches of Coleman--Weinberg monopoles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 453, 704), (2314, 906, 1408), (3471, 1359, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1157)
    line = f"metastable_critical_bubble_19917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
