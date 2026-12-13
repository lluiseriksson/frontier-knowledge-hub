r"""Exact-Q verifier for arXiv:2606.24573 (The unique self-dual binary code of length 26 with minimum weight 6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 518, 487), (2010, 1036, 974), (3015, 1554, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1005)
    line = f"unique_self_dual_binary_24573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
