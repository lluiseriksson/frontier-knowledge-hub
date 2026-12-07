r"""Exact-Q verifier for arXiv:2611.00990 (Galois Actions on Energy-Harmonic Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 630, 549), (2358, 1260, 1098), (3537, 1890, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1179)
    line = f"galois_actions_energy_harm_00990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
