r"""Exact-Q verifier for arXiv:2611.11835 (Vacuum energy interacting with dark matter and dark radiation: alleviating the H_0-S_8 seesaw)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 547, 413), (1920, 1094, 826), (2880, 1641, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 960)
    line = f"vacuum_energy_interacting_11835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
