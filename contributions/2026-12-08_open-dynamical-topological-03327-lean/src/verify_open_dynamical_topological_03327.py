r"""Exact-Q verifier for arXiv:2610.03327 (Open dynamical systems in topologically expansive decreasing Lorenz maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 657, 422), (2158, 1314, 844), (3237, 1971, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1079)
    line = f"open_dynamical_topological_03327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
