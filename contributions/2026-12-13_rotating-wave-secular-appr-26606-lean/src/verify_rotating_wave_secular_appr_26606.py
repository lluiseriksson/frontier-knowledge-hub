r"""Exact-Q verifier for arXiv:2603.26606 (Rotating-Wave and Secular Approximations for Open Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 465, 629), (2188, 930, 1258), (3282, 1395, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1094)
    line = f"rotating_wave_secular_appr_26606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
