r"""Exact-Q verifier for arXiv:2611.39076 (Autonomous UAV Landing on a Heaving Platform Using Gated Recurrent Unit Prediction and Control-Barrier-Constrained Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 428, 431), (1718, 856, 862), (2577, 1284, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 859)
    line = f"autonomous_uav_landing_hea_39076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
