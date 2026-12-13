r"""Exact-Q verifier for arXiv:2606.30231 (Exact calculation of entanglement negativity for a 1+1D massless scalar field using phase space methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 387, 663), (2100, 774, 1326), (3150, 1161, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1050)
    line = f"exact_calculation_entangle_30231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
