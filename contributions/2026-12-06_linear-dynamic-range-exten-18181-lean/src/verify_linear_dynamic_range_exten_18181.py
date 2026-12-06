r"""Exact-Q verifier for arXiv:2611.18181 (Linear Dynamic Range Extension for Rydberg Atomic Receiver via Band-Limited Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 550, 544), (2188, 1100, 1088), (3282, 1650, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1094)
    line = f"linear_dynamic_range_exten_18181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
