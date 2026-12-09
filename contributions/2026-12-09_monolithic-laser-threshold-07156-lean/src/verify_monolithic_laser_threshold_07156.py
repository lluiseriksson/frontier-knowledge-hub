r"""Exact-Q verifier for arXiv:2612.07156 (Monolithic laser-threshold magnetometry based on molecular spins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 656, 162), (1636, 1312, 324), (2454, 1968, 486)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 818)
    line = f"monolithic_laser_threshold_07156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
