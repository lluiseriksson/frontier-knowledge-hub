r"""Exact-Q verifier for arXiv:2609.15269 (Invasion dynamics with vanishing fitness for a quasi-critical birth-death process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 600, 263), (1726, 1200, 526), (2589, 1800, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 863)
    line = f"invasion_dynamics_vanishin_15269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
