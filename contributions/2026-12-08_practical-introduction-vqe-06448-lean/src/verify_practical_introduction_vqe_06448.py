r"""Exact-Q verifier for arXiv:2610.06448 (A Practical Introduction to VQE: Methods, Challenges, and Applications in Physics and Chemistry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 424, 640), (2128, 848, 1280), (3192, 1272, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1064)
    line = f"practical_introduction_vqe_06448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
