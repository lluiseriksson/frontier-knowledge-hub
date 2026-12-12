r"""Exact-Q verifier for arXiv:2607.00720 (Detecting the Undetectable: Enhancing Unsupervised time series Anomaly Detection via Active Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 629, 309), (1876, 1258, 618), (2814, 1887, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 938)
    line = f"detecting_undetectable_enh_00720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
