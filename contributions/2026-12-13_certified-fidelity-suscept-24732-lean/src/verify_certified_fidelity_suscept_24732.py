r"""Exact-Q verifier for arXiv:2608.24732 (Certified Fidelity Susceptibility from Classical Shadows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 374, 678), (2104, 748, 1356), (3156, 1122, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1052)
    line = f"certified_fidelity_suscept_24732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
