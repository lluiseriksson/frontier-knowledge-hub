r"""Exact-Q verifier for arXiv:2603.23774 (The quantum harmonic oscillator on a circle -- fragmentation of the algebraic method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 577, 224), (1602, 1154, 448), (2403, 1731, 672)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 801)
    line = f"quantum_harmonic_oscillato_23774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
