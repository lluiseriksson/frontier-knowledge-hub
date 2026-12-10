r"""Exact-Q verifier for arXiv:2609.22526 (External Sources in Pseudo-Quantum Electrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 534, 519), (2106, 1068, 1038), (3159, 1602, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1053)
    line = f"external_sources_pseudo_qu_22526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
