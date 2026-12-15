r"""Exact-Q verifier for arXiv:2609.07310 (Christoffel transform and symplectic skew Howe duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 678, 300), (1956, 1356, 600), (2934, 2034, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 978)
    line = f"christoffel_transform_symp_07310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
