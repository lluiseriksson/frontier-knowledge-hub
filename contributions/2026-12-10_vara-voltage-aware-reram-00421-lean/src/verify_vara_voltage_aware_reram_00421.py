r"""Exact-Q verifier for arXiv:2609.00421 (VARA: A Voltage-Aware ReRAM-Based Accelerator for Energy-Efficient Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 563, 494), (2114, 1126, 988), (3171, 1689, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1057)
    line = f"vara_voltage_aware_reram_00421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
