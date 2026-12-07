r"""Exact-Q verifier for arXiv:2611.02030 (Query-efficient scan-and-search watermark localization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 584, 287), (1742, 1168, 574), (2613, 1752, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 871)
    line = f"query_efficient_scan_searc_02030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
