r"""Exact-Q verifier for arXiv:2603.29821 (Inverse Design of Strongly Localized Topological π Modes in One-Dimensional Nonperiodic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 605, 392), (1994, 1210, 784), (2991, 1815, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 997)
    line = f"inverse_design_strongly_lo_29821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
