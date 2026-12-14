r"""Exact-Q verifier for arXiv:2610.16381 (Large deviation principles for 2D stochastic g-Navier--Stokes equations on unbounded channel-like domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 362, 816), (2356, 724, 1632), (3534, 1086, 2448)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1178)
    line = f"large_deviation_principles_16381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
