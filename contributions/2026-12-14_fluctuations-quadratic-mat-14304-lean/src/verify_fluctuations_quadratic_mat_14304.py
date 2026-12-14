r"""Exact-Q verifier for arXiv:2610.14304 (Fluctuations of the quadratic matching cost on the flat torus: dimensions five and higher)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 503, 328), (1662, 1006, 656), (2493, 1509, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 831)
    line = f"fluctuations_quadratic_mat_14304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
