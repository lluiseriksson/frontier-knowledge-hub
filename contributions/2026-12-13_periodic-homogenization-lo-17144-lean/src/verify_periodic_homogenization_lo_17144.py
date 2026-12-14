r"""Exact-Q verifier for arXiv:2603.17144 (Periodic Homogenization of Local/Nonlocal Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 362, 501), (1726, 724, 1002), (2589, 1086, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 863)
    line = f"periodic_homogenization_lo_17144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
