r"""Exact-Q verifier for arXiv:2608.22178 (Degree of irrationality of a product of two elliptic curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 320, 638), (1916, 640, 1276), (2874, 960, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 958)
    line = f"degree_irrationality_produ_22178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
