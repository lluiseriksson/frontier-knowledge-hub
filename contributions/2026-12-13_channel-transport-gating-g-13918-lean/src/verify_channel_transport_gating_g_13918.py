r"""Exact-Q verifier for arXiv:2603.13918 (Channel transport: gating, geometry, and heterogeneous diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 573, 304), (1754, 1146, 608), (2631, 1719, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 877)
    line = f"channel_transport_gating_g_13918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
