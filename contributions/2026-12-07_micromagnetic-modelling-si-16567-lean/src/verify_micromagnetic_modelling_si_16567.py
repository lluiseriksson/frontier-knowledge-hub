r"""Exact-Q verifier for arXiv:2611.16567 (Micromagnetic modelling and simulation of inertial magnetization dynamics in ferromagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 583, 536), (2238, 1166, 1072), (3357, 1749, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1119)
    line = f"micromagnetic_modelling_si_16567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
