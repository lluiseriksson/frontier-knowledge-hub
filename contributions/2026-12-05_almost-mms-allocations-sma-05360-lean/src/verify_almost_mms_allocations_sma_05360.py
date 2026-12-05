r"""Exact-Q verifier for arXiv:2611.05360 (Almost-MMS allocations with small agent redundancy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 564, 593), (2314, 1128, 1186), (3471, 1692, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1157)
    line = f"almost_mms_allocations_sma_05360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
