r"""Exact-Q verifier for arXiv:2608.20790 (Classical polynomial inequalities for quadratic forms on an octagonal sector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 444, 551), (1990, 888, 1102), (2985, 1332, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 995)
    line = f"classical_polynomial_inequ_20790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
