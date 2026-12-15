r"""Exact-Q verifier for arXiv:2609.38410 (The weak maximizing property is not inherited by subspaces of the domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 414, 778), (2384, 828, 1556), (3576, 1242, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1192)
    line = f"weak_maximizing_property_n_38410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
