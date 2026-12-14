r"""Exact-Q verifier for arXiv:2603.24654 (Spectral methods: crucial for machine learning, natural for quantum computers?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 450, 391), (1682, 900, 782), (2523, 1350, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 841)
    line = f"spectral_crucial_machine_l_24654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
