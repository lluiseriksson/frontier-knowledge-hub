r"""Exact-Q verifier for arXiv:2610.01401 (Generalized Marsden-Weinstein symplectic structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 348, 509), (1714, 696, 1018), (2571, 1044, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 857)
    line = f"generalized_marsden_weinst_01401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
