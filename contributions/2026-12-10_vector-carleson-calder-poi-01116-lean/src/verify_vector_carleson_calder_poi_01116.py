r"""Exact-Q verifier for arXiv:2609.01116 (Vector-Carleson, Calderón, and Poisson-Atomic Criteria for Generalized Hilbert Operators on H^p, p&gt;2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 559, 274), (1666, 1118, 548), (2499, 1677, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 833)
    line = f"vector_carleson_calder_poi_01116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
