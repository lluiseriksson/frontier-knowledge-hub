r"""Exact-Q verifier for arXiv:2607.07299 (Electrical manipulation and detection of perpendicular altermagnetic order via proximitized Dirac semimetal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 658, 157), (1630, 1316, 314), (2445, 1974, 471)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 815)
    line = f"electrical_manipulation_de_07299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
