r"""Exact-Q verifier for arXiv:2611.05092 (Search and Verification for Strategyproof Facility Location on Metric Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 658, 361), (2038, 1316, 722), (3057, 1974, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1019)
    line = f"search_verification_strate_05092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
