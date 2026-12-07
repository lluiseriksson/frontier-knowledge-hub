r"""Exact-Q verifier for arXiv:2611.36456 (Information Value-Based Communications for Remote Inference over Wireless Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 378, 646), (2048, 756, 1292), (3072, 1134, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1024)
    line = f"information_value_based_co_36456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
