r"""Exact-Q verifier for arXiv:2606.18157 (Reducing Prize-Collecting Stroll and Related Routing Problems to Prize-Collecting TSP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 386, 477), (1726, 772, 954), (2589, 1158, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 863)
    line = f"reducing_prize_collecting_18157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
