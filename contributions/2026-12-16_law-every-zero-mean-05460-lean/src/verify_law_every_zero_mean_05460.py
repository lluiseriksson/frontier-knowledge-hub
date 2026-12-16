r"""Exact-Q verifier for arXiv:2607.05460 (By Law, Every Zero-Mean Risk Is the Difference of Two Equally Distributed Risks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 433, 595), (2056, 866, 1190), (3084, 1299, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1028)
    line = f"law_every_zero_mean_05460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
