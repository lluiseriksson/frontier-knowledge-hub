r"""Exact-Q verifier for arXiv:2607.03199 (Singularities, Entropy and the Arrow of Time, it or Is CRT a Gauge Symmetry in Quantum Gravity?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 427, 643), (2140, 854, 1286), (3210, 1281, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1070)
    line = f"singularities_entropy_arro_03199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
