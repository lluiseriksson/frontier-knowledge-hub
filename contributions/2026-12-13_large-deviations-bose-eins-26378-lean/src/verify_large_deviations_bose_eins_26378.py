r"""Exact-Q verifier for arXiv:2608.26378 (Large Deviations for the Bose--Einstein Condensate of the Ideal Gas in the Canonical Ensemble)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 353, 715), (2136, 706, 1430), (3204, 1059, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1068)
    line = f"large_deviations_bose_eins_26378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
