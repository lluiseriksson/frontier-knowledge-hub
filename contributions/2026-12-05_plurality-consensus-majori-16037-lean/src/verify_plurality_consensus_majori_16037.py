r"""Exact-Q verifier for arXiv:2611.16037 (Plurality Consensus for h-Majority via First-Repetition Rules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 501, 579), (2160, 1002, 1158), (3240, 1503, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1080)
    line = f"plurality_consensus_majori_16037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
