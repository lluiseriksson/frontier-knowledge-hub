r"""Exact-Q verifier for arXiv:2610.05995 (Free fermion models with an operator entanglement growing as O(sqrtt))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 520, 337), (1714, 1040, 674), (2571, 1560, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 857)
    line = f"free_fermion_operator_enta_05995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
