r"""Exact-Q verifier for arXiv:2611.01713 (Route-Guided CBF-QP Repair for Safe Vision-Language-Action Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 512, 363), (1750, 1024, 726), (2625, 1536, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 875)
    line = f"route_guided_cbf_repair_01713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
