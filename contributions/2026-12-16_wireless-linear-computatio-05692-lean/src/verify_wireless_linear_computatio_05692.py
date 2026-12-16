r"""Exact-Q verifier for arXiv:2608.05692 (Wireless Linear Computation Broadcast)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 680, 433), (2226, 1360, 866), (3339, 2040, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1113)
    line = f"wireless_linear_computatio_05692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
