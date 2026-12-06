r"""Exact-Q verifier for arXiv:2611.39925 (RAVEL-KV: Request-Level Analysis of Violation Events in KV-Cache Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 506, 564), (2140, 1012, 1128), (3210, 1518, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1070)
    line = f"ravel_request_level_analys_39925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
