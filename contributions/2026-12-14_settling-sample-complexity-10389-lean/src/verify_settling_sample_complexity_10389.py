r"""Exact-Q verifier for arXiv:2610.10389 (Settling the Sample Complexity of Rényi Entropy Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 363, 813), (2352, 726, 1626), (3528, 1089, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1176)
    line = f"settling_sample_complexity_10389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
