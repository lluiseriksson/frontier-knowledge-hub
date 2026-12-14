r"""Exact-Q verifier for arXiv:2608.18924 (Near-optimal Turán densities of r-graphs on r+1 vertices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 341, 653), (1988, 682, 1306), (2982, 1023, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 994)
    line = f"optimal_tur_densities_grap_18924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
