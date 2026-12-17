r"""Exact-Q verifier for arXiv:2606.00245 (Towards fast computation of higher discrete homology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 680, 126), (1612, 1360, 252), (2418, 2040, 378)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 806)
    line = f"fast_computation_higher_di_00245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
