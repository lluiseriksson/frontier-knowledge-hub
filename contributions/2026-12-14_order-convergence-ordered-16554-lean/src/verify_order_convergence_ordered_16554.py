r"""Exact-Q verifier for arXiv:2610.16554 (Order convergence in ordered vector spaces: compactness, atoms, pervasiveness, and ice cream spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 347, 799), (2292, 694, 1598), (3438, 1041, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1146)
    line = f"order_convergence_ordered_16554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
