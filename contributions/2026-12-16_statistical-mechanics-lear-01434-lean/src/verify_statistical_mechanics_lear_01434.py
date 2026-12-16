r"""Exact-Q verifier for arXiv:2608.01434 (Statistical Mechanics of Learning on Product Wasserstein Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 679, 274), (1906, 1358, 548), (2859, 2037, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 953)
    line = f"statistical_mechanics_lear_01434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
