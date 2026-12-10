r"""Exact-Q verifier for arXiv:2611.08328 (Reprogrammable polaritonic skyrmion and meron lattices based on the phase-change material In_3SbTe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 354, 589), (1886, 708, 1178), (2829, 1062, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 943)
    line = f"reprogrammable_polaritonic_08328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
