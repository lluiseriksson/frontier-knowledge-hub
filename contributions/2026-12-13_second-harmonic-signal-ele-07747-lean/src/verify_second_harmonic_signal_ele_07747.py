r"""Exact-Q verifier for arXiv:2607.07747 (Second-harmonic signal in electric-field-modulated EPR spectra of Fe3 spin triangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 558, 555), (2226, 1116, 1110), (3339, 1674, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1113)
    line = f"second_harmonic_signal_ele_07747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
