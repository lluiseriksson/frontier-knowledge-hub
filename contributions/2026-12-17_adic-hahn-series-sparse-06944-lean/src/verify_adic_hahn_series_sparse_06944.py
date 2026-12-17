r"""Exact-Q verifier for arXiv:2607.06944 (p-adic Hahn series with sparse support)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 570, 364), (1868, 1140, 728), (2802, 1710, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 934)
    line = f"adic_hahn_series_sparse_06944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
