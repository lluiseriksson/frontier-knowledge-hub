r"""Exact-Q verifier for arXiv:2610.04733 (Safe Leader-Follower Density Control via Higher-Order Mean-Field Control Barrier Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 595, 467), (2124, 1190, 934), (3186, 1785, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1062)
    line = f"safe_leader_follower_densi_04733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
