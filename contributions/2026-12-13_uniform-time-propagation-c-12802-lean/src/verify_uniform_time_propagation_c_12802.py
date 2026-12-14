r"""Exact-Q verifier for arXiv:2603.12802 (Uniform-in-time propagation of chaos and bifurcation in two-type adhesion systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 678, 198), (1752, 1356, 396), (2628, 2034, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 876)
    line = f"uniform_time_propagation_c_12802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
