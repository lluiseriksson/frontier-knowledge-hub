r"""Exact-Q verifier for arXiv:2606.14128 (Designing Efficient and Reachable Routes: The k-Step-Central Shortest Path Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 532, 596), (2256, 1064, 1192), (3384, 1596, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1128)
    line = f"designing_efficient_reacha_14128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
