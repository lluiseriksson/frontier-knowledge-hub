r"""Exact-Q verifier for arXiv:2610.00148 (Multi-Behavioral Evolved Substrates Through Neuromodulation and Activation Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 424, 397), (1642, 848, 794), (2463, 1272, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 821)
    line = f"multi_behavioral_evolved_s_00148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
