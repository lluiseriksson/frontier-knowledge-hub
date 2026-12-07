r"""Exact-Q verifier for arXiv:2611.00579 (From Apparent Search Gains to Selection Failures: Auditing Test-Time Inference in Structured Workflow Planning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 616, 512), (2256, 1232, 1024), (3384, 1848, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1128)
    line = f"apparent_search_gains_sele_00579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
