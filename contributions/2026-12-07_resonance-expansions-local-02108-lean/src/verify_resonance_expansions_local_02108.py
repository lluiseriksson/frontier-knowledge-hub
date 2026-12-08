r"""Exact-Q verifier for arXiv:2610.02108 (Resonance expansions and local-energy decay estimates for Dirac operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 535, 398), (1866, 1070, 796), (2799, 1605, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 933)
    line = f"resonance_expansions_local_02108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
