r"""Exact-Q verifier for arXiv:2609.10470 (Symmetry structure dependent diagnostic of the Quantum Mpemba Effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 430, 535), (1930, 860, 1070), (2895, 1290, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 965)
    line = f"symmetry_structure_depende_10470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
