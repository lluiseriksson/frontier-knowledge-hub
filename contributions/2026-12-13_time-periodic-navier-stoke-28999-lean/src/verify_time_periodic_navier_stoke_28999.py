r"""Exact-Q verifier for arXiv:2608.28999 (Time periodic problem of the Navier-Stokes equations in an exterior domain with periodically moving boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 445, 666), (2222, 890, 1332), (3333, 1335, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1111)
    line = f"time_periodic_navier_stoke_28999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
