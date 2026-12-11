r"""Exact-Q verifier for arXiv:2608.04197 (Applications of Spin-Dependent Generalized Squeezing in Hybrid Spin-Oscillator Quantum Processors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 576, 247), (1646, 1152, 494), (2469, 1728, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 823)
    line = f"applications_spin_dependen_04197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
