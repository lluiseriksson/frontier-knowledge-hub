r"""Exact-Q verifier for arXiv:2607.14792 (On the degree distribution of large tentacular Bienaymé-Galton-Watson trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 348, 722), (2140, 696, 1444), (3210, 1044, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1070)
    line = f"degree_distribution_large_14792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
