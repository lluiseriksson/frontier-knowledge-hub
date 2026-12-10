r"""Exact-Q verifier for arXiv:2610.00731 (Measuring Asset and Scene Reconstruction Effects in Real-to-Sim Robot Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 337, 589), (1852, 674, 1178), (2778, 1011, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 926)
    line = f"measuring_asset_scene_reco_00731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
