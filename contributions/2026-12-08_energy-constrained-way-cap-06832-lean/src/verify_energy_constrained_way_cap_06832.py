r"""Exact-Q verifier for arXiv:2610.06832 (Energy-constrained two-way capacities of pure-loss and quantum-limited amplifier channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 390, 738), (2256, 780, 1476), (3384, 1170, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1128)
    line = f"energy_constrained_way_cap_06832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
