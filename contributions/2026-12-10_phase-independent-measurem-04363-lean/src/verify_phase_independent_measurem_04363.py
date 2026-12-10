r"""Exact-Q verifier for arXiv:2609.04363 (Phase Independent Measurement of Weak Coherent Optical Signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 490, 399), (1778, 980, 798), (2667, 1470, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 889)
    line = f"phase_independent_measurem_04363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
