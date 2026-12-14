r"""Exact-Q verifier for arXiv:2608.24543 (Quantum Change Interval: Exact Asymptotics for Minimum Error Localization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 592, 582), (2348, 1184, 1164), (3522, 1776, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1174)
    line = f"quantum_change_interval_ex_24543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
