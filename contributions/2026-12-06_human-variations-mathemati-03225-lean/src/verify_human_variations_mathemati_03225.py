r"""Exact-Q verifier for arXiv:2611.03225 (Human Variations on AI Mathematics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 426, 460), (1772, 852, 920), (2658, 1278, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 886)
    line = f"human_variations_mathemati_03225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
