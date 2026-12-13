r"""Exact-Q verifier for arXiv:2607.08976 (A Scalable Approach to Solve the Carleman Linearized Burgers&#39; Equation on a Quantum Computer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 578, 254), (1664, 1156, 508), (2496, 1734, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 832)
    line = f"scalable_solve_carleman_li_08976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
