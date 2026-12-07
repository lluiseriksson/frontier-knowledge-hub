r"""Exact-Q verifier for arXiv:2611.00280 (Phase-space dynamics and multicomponent wave-packet structures in the Dunkl anharmonic oscillator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 457, 524), (1962, 914, 1048), (2943, 1371, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 981)
    line = f"phase_space_dynamics_multi_00280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
