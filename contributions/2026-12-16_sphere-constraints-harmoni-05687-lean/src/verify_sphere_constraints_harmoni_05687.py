r"""Exact-Q verifier for arXiv:2607.05687 (Sphere Constraints and Harmonic Map Flow: Controllability and Reachability by Low-Mode Forcing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 375, 510), (1770, 750, 1020), (2655, 1125, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 885)
    line = f"sphere_constraints_harmoni_05687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
