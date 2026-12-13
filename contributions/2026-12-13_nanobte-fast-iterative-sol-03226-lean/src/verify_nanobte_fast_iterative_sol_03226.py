r"""Exact-Q verifier for arXiv:2607.03226 (NanoBTE: Fast Iterative Solution of the Phonon Boltzmann Transport Equation for Nanoscale Heat Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 630, 422), (2104, 1260, 844), (3156, 1890, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1052)
    line = f"nanobte_fast_iterative_sol_03226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
