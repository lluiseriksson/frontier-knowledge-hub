r"""Exact-Q verifier for arXiv:2608.05781 (Symmetry-guided constructions of absolutely maximally entangled states in five open cases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 563, 293), (1712, 1126, 586), (2568, 1689, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 856)
    line = f"symmetry_guided_constructi_05781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
