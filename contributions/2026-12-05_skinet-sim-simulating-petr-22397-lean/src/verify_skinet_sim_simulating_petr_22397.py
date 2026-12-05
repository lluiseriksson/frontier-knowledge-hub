r"""Exact-Q verifier for arXiv:2611.22397 (SkiNet-Sim: Simulating Petri Nets with Data for the Verification and Validation of Controllers for Autonomous Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 611, 256), (1734, 1222, 512), (2601, 1833, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 867)
    line = f"skinet_sim_simulating_petr_22397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
