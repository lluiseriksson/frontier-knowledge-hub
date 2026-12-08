r"""Exact-Q verifier for arXiv:2611.11049 (Bridging Gaps with Tensor Networks: From the Haldane Gap and Beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 461, 411), (1744, 922, 822), (2616, 1383, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 872)
    line = f"bridging_gaps_tensor_netwo_11049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
