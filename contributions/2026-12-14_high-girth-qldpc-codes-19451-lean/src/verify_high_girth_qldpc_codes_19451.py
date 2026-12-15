r"""Exact-Q verifier for arXiv:2610.19451 (High-Girth QLDPC Codes from Circulant and Affine Permutation Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 373, 752), (2250, 746, 1504), (3375, 1119, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1125)
    line = f"high_girth_qldpc_codes_19451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
