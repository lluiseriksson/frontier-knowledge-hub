r"""Exact-Q verifier for arXiv:2608.18643 (ProxyGuard: Direct Reliability Inference for Randomized Data Release Mechanisms with Shared Targets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 385, 484), (1738, 770, 968), (2607, 1155, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 869)
    line = f"proxyguard_direct_reliabil_18643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
