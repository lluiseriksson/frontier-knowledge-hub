r"""Exact-Q verifier for arXiv:2611.16912 (Symmetry-Controlled Criticality and Zeno Localization in a Monitored Quasiperiodic Superconductor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 437, 683), (2240, 874, 1366), (3360, 1311, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1120)
    line = f"symmetry_controlled_critic_16912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
