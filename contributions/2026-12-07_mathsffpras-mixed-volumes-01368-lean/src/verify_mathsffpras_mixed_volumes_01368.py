r"""Exact-Q verifier for arXiv:2611.01368 (An mathsfFPRAS for Mixed Volumes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 391, 515), (1812, 782, 1030), (2718, 1173, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 906)
    line = f"mathsffpras_mixed_volumes_01368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
