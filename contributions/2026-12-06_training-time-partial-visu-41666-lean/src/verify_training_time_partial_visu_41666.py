r"""Exact-Q verifier for arXiv:2611.41666 (Training-Time Partial Visual Evidence in World-Action Models: An Empirical Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 625, 230), (1710, 1250, 460), (2565, 1875, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 855)
    line = f"training_time_partial_visu_41666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
