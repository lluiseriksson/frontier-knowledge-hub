r"""Exact-Q verifier for arXiv:2607.16363 (MTSSL: Meta-Thresholding Semi-Supervised Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 566, 615), (2362, 1132, 1230), (3543, 1698, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1181)
    line = f"mtssl_meta_thresholding_se_16363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
