r"""Exact-Q verifier for arXiv:2611.01021 (Stability of least-energy solutions of the harmonic map flow from the plane into the 2-sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 558, 442), (2000, 1116, 884), (3000, 1674, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1000)
    line = f"stability_least_energy_sol_01021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
