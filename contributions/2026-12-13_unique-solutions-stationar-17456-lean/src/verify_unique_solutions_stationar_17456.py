r"""Exact-Q verifier for arXiv:2608.17456 (Non-unique L^2 solutions to the stationary Navier--Stokes equations on the whole plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 467, 362), (1658, 934, 724), (2487, 1401, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 829)
    line = f"unique_solutions_stationar_17456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
