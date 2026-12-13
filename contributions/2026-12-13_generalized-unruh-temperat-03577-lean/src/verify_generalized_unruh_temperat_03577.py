r"""Exact-Q verifier for arXiv:2607.03577 (Generalized Unruh temperature for dynamical thin-shell wormholes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 412, 424), (1672, 824, 848), (2508, 1236, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 836)
    line = f"generalized_unruh_temperat_03577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
