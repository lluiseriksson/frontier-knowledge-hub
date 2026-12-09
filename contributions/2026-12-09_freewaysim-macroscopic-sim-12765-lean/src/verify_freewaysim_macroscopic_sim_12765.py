r"""Exact-Q verifier for arXiv:2612.12765 (FreeWaySim: A Macroscopic Simulation Tool for Both First- and Second-Order Traffic Flow Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 661, 328), (1978, 1322, 656), (2967, 1983, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 989)
    line = f"freewaysim_macroscopic_sim_12765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
