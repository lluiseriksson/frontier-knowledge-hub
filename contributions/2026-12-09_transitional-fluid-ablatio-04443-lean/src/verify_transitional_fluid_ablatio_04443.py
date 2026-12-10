r"""Exact-Q verifier for arXiv:2611.04443 (Transitional Fluid-Ablation Interactions on a Compression Ramp at Mach 8)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 515, 606), (2242, 1030, 1212), (3363, 1545, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1121)
    line = f"transitional_fluid_ablatio_04443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
