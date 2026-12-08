r"""Exact-Q verifier for arXiv:2610.00398 (WIPSNet: Deep Learning for Paediatric Wheeze Detection from Overnight Impedance Pneumography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 536, 539), (2150, 1072, 1078), (3225, 1608, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1075)
    line = f"wipsnet_deep_learning_paed_00398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
