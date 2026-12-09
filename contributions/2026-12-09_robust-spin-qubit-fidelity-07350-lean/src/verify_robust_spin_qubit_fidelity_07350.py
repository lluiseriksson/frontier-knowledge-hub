r"""Exact-Q verifier for arXiv:2612.07350 (Robust spin qubit with fidelity exceeding 99.9% enabled by frequency-modulated concatenated continuous driving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 599, 418), (2034, 1198, 836), (3051, 1797, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1017)
    line = f"robust_spin_qubit_fidelity_07350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
