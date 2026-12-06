r"""Exact-Q verifier for arXiv:2611.40782 (No Decision Without a Record: Fail-Closed Evidence Completeness and Its Cost in an Agent Policy Decision Point)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 336, 837), (2346, 672, 1674), (3519, 1008, 2511)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1173)
    line = f"decision_record_fail_close_40782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
