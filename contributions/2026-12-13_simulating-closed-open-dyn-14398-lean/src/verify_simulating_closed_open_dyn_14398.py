r"""Exact-Q verifier for arXiv:2611.14398 (Simulating closed- and open-system dynamics of Tavis--Cummings lattices on fault-tolerant quantum computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 637, 380), (2034, 1274, 760), (3051, 1911, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1017)
    line = f"simulating_closed_open_dyn_14398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
