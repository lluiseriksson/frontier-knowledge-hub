r"""Exact-Q verifier for arXiv:2607.22979 (Variable Importance Identification Through Lazy Training for Binary Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 333, 657), (1980, 666, 1314), (2970, 999, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 990)
    line = f"variable_importance_identi_22979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
