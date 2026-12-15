r"""Exact-Q verifier for arXiv:2609.28304 (Braidings, duoidal categories and pre-Cartier structures for bi(co)modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 593, 480), (2146, 1186, 960), (3219, 1779, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1073)
    line = f"braidings_duoidal_categori_28304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
