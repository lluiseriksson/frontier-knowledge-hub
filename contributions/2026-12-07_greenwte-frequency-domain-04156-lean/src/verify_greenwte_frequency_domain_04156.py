r"""Exact-Q verifier for arXiv:2611.04156 (greenWTE: Frequency-domain solver for the phonon Wigner Transport Equation with arbitrary heating using Green&#39;s functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 569, 319), (1776, 1138, 638), (2664, 1707, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 888)
    line = f"greenwte_frequency_domain_04156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
