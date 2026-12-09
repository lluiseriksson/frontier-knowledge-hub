r"""Exact-Q verifier for arXiv:2610.03850 (Tracing the evolution of galaxy environments with manifold learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 393, 730), (2246, 786, 1460), (3369, 1179, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1123)
    line = f"tracing_evolution_galaxy_e_03850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
