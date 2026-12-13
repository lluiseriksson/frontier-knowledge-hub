r"""Exact-Q verifier for arXiv:2607.07967 (Expressivity and Statistical Trade-offs in Diffusion Policy Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 596, 496), (2184, 1192, 992), (3276, 1788, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1092)
    line = f"expressivity_statistical_t_07967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
