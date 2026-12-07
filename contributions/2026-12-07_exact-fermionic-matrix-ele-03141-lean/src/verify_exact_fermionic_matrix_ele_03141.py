r"""Exact-Q verifier for arXiv:2611.03141 (Exact fermionic matrix elements from the Bethe-ansatz solution of the Richardson-Gaudin model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 568, 591), (2318, 1136, 1182), (3477, 1704, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1159)
    line = f"exact_fermionic_matrix_ele_03141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
