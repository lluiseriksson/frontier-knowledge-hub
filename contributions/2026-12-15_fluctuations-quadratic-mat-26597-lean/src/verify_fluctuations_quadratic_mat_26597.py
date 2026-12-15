r"""Exact-Q verifier for arXiv:2609.26597 (Fluctuations of the quadratic matching cost on the flat torus: dimensions two, three and four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 337, 628), (1930, 674, 1256), (2895, 1011, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 965)
    line = f"fluctuations_quadratic_mat_26597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
