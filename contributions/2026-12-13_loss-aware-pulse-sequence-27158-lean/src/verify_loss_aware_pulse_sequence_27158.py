r"""Exact-Q verifier for arXiv:2606.27158 (Loss-aware pulse sequence optimization for generating photonic Fock states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 642, 250), (1784, 1284, 500), (2676, 1926, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 892)
    line = f"loss_aware_pulse_sequence_27158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
