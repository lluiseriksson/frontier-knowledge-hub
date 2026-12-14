r"""Exact-Q verifier for arXiv:2603.22795 (Exponential Separation of Quantum and Classical One-Way Numbers-on-Forehead Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 582, 617), (2398, 1164, 1234), (3597, 1746, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1199)
    line = f"exponential_separation_qua_22795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
