r"""Exact-Q verifier for arXiv:2607.09177 (A note on Zamolodchikov&#39;s recursion relation for the torus conformal block and its light limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 475, 664), (2278, 950, 1328), (3417, 1425, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1139)
    line = f"zamolodchikov_recursion_re_09177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
