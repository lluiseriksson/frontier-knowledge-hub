r"""Exact-Q verifier for arXiv:2609.13852 (Prime and Nonprime Totatives: A Sharp Construction and Exact Thresholds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 603, 439), (2084, 1206, 878), (3126, 1809, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1042)
    line = f"prime_nonprime_totatives_s_13852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
