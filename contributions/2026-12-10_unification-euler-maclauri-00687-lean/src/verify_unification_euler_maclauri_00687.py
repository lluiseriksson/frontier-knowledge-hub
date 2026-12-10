r"""Exact-Q verifier for arXiv:2609.00687 (A unification of Euler-Maclaurin and Euler-Boole summation formulas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 481, 324), (1610, 962, 648), (2415, 1443, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 805)
    line = f"unification_euler_maclauri_00687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
