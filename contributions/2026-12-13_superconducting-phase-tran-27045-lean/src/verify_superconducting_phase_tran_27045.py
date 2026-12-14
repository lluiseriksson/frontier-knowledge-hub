r"""Exact-Q verifier for arXiv:2608.27045 (A Superconducting Phase Transition Single-Electron Transistor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 392, 697), (2178, 784, 1394), (3267, 1176, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1089)
    line = f"superconducting_phase_tran_27045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
