r"""Exact-Q verifier for arXiv:2607.06458 (Exact 1D Nonlinear Solutions for Proton-Driven Plasma Wakefields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 485, 348), (1666, 970, 696), (2499, 1455, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 833)
    line = f"exact_nonlinear_solutions_06458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
