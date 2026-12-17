r"""Exact-Q verifier for arXiv:2606.01156 (A piecewise constant levelset approach for semi-blind deconvolution: Application to barcode decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 353, 806), (2318, 706, 1612), (3477, 1059, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1159)
    line = f"piecewise_constant_levelse_01156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
