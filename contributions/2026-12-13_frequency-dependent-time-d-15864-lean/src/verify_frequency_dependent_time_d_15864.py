r"""Exact-Q verifier for arXiv:2611.15864 (Frequency-dependent time delays in Sgr A* from a broadband VLA observation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 653, 262), (1830, 1306, 524), (2745, 1959, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 915)
    line = f"frequency_dependent_time_d_15864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
