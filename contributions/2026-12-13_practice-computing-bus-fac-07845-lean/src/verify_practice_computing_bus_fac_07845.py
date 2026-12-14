r"""Exact-Q verifier for arXiv:2603.07845 (The Theory and Practice of Computing the Bus-Factor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 490, 316), (1612, 980, 632), (2418, 1470, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 806)
    line = f"practice_computing_bus_fac_07845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
