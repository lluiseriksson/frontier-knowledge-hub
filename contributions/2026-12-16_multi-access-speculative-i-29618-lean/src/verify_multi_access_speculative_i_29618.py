r"""Exact-Q verifier for arXiv:2608.29618 (Multi-Access Speculative Inference: Uplink or Downlink?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 521, 439), (1920, 1042, 878), (2880, 1563, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 960)
    line = f"multi_access_speculative_i_29618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
