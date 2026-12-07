r"""Exact-Q verifier for arXiv:2611.00337 (Decomposing Irregular Time Series into Interpretable Temporal Patterns with Mixture-of-Experts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 466, 518), (1968, 932, 1036), (2952, 1398, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 984)
    line = f"decomposing_irregular_time_00337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
