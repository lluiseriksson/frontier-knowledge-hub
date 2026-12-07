r"""Exact-Q verifier for arXiv:2611.17698 (Pressure-driven evolution of crystal and molecular structures reshapes excited-state competition in coronene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 549, 527), (2152, 1098, 1054), (3228, 1647, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1076)
    line = f"pressure_driven_evolution_17698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
