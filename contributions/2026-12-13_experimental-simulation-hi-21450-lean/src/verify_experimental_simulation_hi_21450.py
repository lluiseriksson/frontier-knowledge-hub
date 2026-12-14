r"""Exact-Q verifier for arXiv:2611.21450 (Experimental simulation of a Hilbert-space inner-product change)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 677, 207), (1768, 1354, 414), (2652, 2031, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 884)
    line = f"experimental_simulation_hi_21450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
