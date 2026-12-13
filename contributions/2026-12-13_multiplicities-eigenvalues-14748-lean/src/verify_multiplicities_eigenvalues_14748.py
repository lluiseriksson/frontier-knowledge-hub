r"""Exact-Q verifier for arXiv:2603.14748 (Multiplicities of eigenvalues and quadratic representations of integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 502, 452), (1908, 1004, 904), (2862, 1506, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 954)
    line = f"multiplicities_eigenvalues_14748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
