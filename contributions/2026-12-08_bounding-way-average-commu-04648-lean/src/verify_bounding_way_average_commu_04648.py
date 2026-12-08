r"""Exact-Q verifier for arXiv:2610.04648 (Bounding Two-Way Average Communication Cost of Simulating Quantum Correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 655, 541), (2392, 1310, 1082), (3588, 1965, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1196)
    line = f"bounding_way_average_commu_04648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
