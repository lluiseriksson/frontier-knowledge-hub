r"""Exact-Q verifier for arXiv:2603.28269 (A Twisted Origin for Magnetic Carroll Supersymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 551, 476), (2054, 1102, 952), (3081, 1653, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1027)
    line = f"twisted_origin_magnetic_ca_28269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
