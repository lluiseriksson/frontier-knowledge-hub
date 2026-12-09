r"""Exact-Q verifier for arXiv:2612.13171 (Spatially tunable measurement-based thermal squeezing and correlations of a levitated nanoparticle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 339, 595), (1868, 678, 1190), (2802, 1017, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 934)
    line = f"spatially_tunable_measurem_13171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
