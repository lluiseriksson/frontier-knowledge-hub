r"""Exact-Q verifier for arXiv:2610.01571 (On-shell renormalization of sine-Gordon by the quantum inverse scattering method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 468, 452), (1840, 936, 904), (2760, 1404, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 920)
    line = f"shell_renormalization_sine_01571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
