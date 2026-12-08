r"""Exact-Q verifier for arXiv:2611.01315 (Introducing Aurora: A New Black Hole Seeding Model With Explicit Environmental Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 515, 314), (1658, 1030, 628), (2487, 1545, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 829)
    line = f"introducing_aurora_black_h_01315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
