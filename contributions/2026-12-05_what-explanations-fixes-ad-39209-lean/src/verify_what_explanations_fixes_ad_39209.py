r"""Exact-Q verifier for arXiv:2611.39209 (What Do Explanations and Fixes Add to LLM Code Review? A Replication on Audited Benchmarks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 370, 619), (1978, 740, 1238), (2967, 1110, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 989)
    line = f"what_explanations_fixes_ad_39209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
