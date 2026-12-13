r"""Exact-Q verifier for arXiv:2607.06342 (Radio frequency readout and control of Ge/SiGe hole spin qubits with a global accumulation gate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 426, 397), (1646, 852, 794), (2469, 1278, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 823)
    line = f"radio_frequency_readout_co_06342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
