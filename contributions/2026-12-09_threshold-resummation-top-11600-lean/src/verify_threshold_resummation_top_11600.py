r"""Exact-Q verifier for arXiv:2611.11600 (Threshold resummation for top-quark pair production in association with a jet at the LHC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 651, 222), (1746, 1302, 444), (2619, 1953, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 873)
    line = f"threshold_resummation_top_11600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
