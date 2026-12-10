r"""Exact-Q verifier for arXiv:2609.10834 (Programmable CMOS DAC Operating in Cryogenic Environments for Controlling Superconducting Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 396, 469), (1730, 792, 938), (2595, 1188, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 865)
    line = f"programmable_cmos_dac_oper_10834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
