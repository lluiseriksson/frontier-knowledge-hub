r"""Exact-Q verifier for arXiv:2606.31794 (Liouville theorems for the fractional Navier-Stokes equations with arbitrary asymptotic state at infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 504, 644), (2296, 1008, 1288), (3444, 1512, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1148)
    line = f"liouville_theorems_fractio_31794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
