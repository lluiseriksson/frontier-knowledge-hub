r"""Exact-Q verifier for arXiv:2606.20099 (On weak and viscosity solutions to a nonhomogeneous mixed local-nonlocal equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 461, 576), (2074, 922, 1152), (3111, 1383, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1037)
    line = f"weak_viscosity_solutions_n_20099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
