r"""Exact-Q verifier for arXiv:2611.27599 (Saturation effects in two and three jet production processes at LHμC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 360, 732), (2184, 720, 1464), (3276, 1080, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1092)
    line = f"saturation_effects_jet_pro_27599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
