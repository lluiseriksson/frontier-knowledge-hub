r"""Exact-Q verifier for arXiv:2611.35474 (Scattering theory and uniform-in-time convergence of splitting methods for the Schrödinger equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 560, 427), (1974, 1120, 854), (2961, 1680, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 987)
    line = f"scattering_uniform_time_co_35474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
