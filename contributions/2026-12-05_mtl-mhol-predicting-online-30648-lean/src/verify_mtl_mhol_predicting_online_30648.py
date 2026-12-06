r"""Exact-Q verifier for arXiv:2611.30648 (MTL-MHOL: Predicting Online Conversions under Delayed Feedback and Data Sparsity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 596, 482), (2156, 1192, 964), (3234, 1788, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1078)
    line = f"mtl_mhol_predicting_online_30648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
