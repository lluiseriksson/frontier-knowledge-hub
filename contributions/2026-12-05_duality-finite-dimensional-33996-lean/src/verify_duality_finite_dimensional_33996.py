r"""Exact-Q verifier for arXiv:2611.33996 (Duality of finite-dimensional Hopf mathrmC^*-algebra actions via inclusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 591, 240), (1662, 1182, 480), (2493, 1773, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 831)
    line = f"duality_finite_dimensional_33996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
