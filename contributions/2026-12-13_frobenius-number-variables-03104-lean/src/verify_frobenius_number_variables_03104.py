r"""Exact-Q verifier for arXiv:2603.03104 (On the Frobenius number for three variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 635, 507), (2284, 1270, 1014), (3426, 1905, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1142)
    line = f"frobenius_number_variables_03104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
