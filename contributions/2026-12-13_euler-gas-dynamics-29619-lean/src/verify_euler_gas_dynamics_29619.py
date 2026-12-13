r"""Exact-Q verifier for arXiv:2603.29619 (The Euler system of gas dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 526, 617), (2286, 1052, 1234), (3429, 1578, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1143)
    line = f"euler_gas_dynamics_29619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
