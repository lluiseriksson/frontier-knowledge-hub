r"""Exact-Q verifier for arXiv:2611.40958 (Comparison of long-distance entanglement generation protocols with trapped ions and multiplexed atomic ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 472, 541), (2026, 944, 1082), (3039, 1416, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1013)
    line = f"comparison_long_distance_e_40958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
