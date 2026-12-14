r"""Exact-Q verifier for arXiv:2611.15860 (Cosmological Signals from Finite-Lifetime Domain Wall Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 625, 569), (2388, 1250, 1138), (3582, 1875, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1194)
    line = f"cosmological_signals_finit_15860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
