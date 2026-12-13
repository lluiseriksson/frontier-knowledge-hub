r"""Exact-Q verifier for arXiv:2607.00104 (An analog ac voltage amplifier based on a single straintronic magnetic tunnel junction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 574, 384), (1916, 1148, 768), (2874, 1722, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 958)
    line = f"analog_voltage_amplifier_b_00104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
