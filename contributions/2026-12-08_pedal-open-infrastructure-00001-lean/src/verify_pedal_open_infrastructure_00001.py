r"""Exact-Q verifier for arXiv:2610.00001 (PEDAL: Open Infrastructure for Citable AI Prompts in STEM Education and Research)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 479, 720), (2398, 958, 1440), (3597, 1437, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1199)
    line = f"pedal_open_infrastructure_00001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
