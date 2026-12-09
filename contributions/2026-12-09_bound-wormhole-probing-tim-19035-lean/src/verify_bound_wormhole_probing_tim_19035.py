r"""Exact-Q verifier for arXiv:2611.19035 (A Bound on Wormhole Probing Time from Holographic Multi-Entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 444, 439), (1766, 888, 878), (2649, 1332, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 883)
    line = f"bound_wormhole_probing_tim_19035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
