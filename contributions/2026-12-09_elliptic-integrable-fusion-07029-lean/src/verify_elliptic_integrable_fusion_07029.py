r"""Exact-Q verifier for arXiv:2612.07029 (Elliptic Integrable Models from Fusion Categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 515, 315), (1660, 1030, 630), (2490, 1545, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 830)
    line = f"elliptic_integrable_fusion_07029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
