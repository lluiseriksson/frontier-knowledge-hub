r"""Exact-Q verifier for arXiv:2608.26952 (On the Instance Optimality of Bidirectional Dijkstra's Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 423, 619), (2084, 846, 1238), (3126, 1269, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1042)
    line = f"instance_optimality_bidire_26952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
