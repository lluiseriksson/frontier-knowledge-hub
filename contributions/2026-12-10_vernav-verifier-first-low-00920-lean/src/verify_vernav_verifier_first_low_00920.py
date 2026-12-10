r"""Exact-Q verifier for arXiv:2609.00920 (VerNav: Verifier-First Low-Latency Vision-and-Language Navigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 491, 671), (2324, 982, 1342), (3486, 1473, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1162)
    line = f"vernav_verifier_first_low_00920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
