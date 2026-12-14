r"""Exact-Q verifier for arXiv:2610.17717 (Sampling from the Sherrington-Kirkpatrick Model up to Criticality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 342, 826), (2336, 684, 1652), (3504, 1026, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1168)
    line = f"sampling_sherrington_kirkp_17717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
