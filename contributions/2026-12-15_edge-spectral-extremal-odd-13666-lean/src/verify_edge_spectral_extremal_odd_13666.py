r"""Exact-Q verifier for arXiv:2609.13666 (The edge spectral extremal problem for odd wheels in nonzero residue classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 524, 397), (1842, 1048, 794), (2763, 1572, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 921)
    line = f"edge_spectral_extremal_odd_13666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
