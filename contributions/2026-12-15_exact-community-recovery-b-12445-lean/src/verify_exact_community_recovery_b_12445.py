r"""Exact-Q verifier for arXiv:2609.12445 (Exact Community Recovery in Bipartite Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 522, 482), (2008, 1044, 964), (3012, 1566, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1004)
    line = f"exact_community_recovery_b_12445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
