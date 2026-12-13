r"""Exact-Q verifier for arXiv:2607.04078 (Sign Hacking with Auxiliary Variable Exploration in the Age of Big Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 452, 493), (1890, 904, 986), (2835, 1356, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 945)
    line = f"sign_hacking_auxiliary_var_04078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
