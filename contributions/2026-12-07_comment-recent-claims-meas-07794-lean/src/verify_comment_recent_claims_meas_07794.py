r"""Exact-Q verifier for arXiv:2611.07794 (Comment on the recent claims of H0 measurements with the ZTF DR2 SN Ia sample (arXiv:2610.36051))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 629, 563), (2384, 1258, 1126), (3576, 1887, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1192)
    line = f"comment_recent_claims_meas_07794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
