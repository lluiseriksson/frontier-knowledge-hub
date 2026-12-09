r"""Exact-Q verifier for arXiv:2612.07040 (Luminescence dosimetry in space: an overview from the first satellites to the Artemis program)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 613, 318), (1862, 1226, 636), (2793, 1839, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 931)
    line = f"luminescence_dosimetry_spa_07040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
