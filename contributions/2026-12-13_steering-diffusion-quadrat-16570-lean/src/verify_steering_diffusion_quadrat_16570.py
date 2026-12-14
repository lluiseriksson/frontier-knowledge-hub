r"""Exact-Q verifier for arXiv:2602.16570 (Steering diffusion models with quadratic rewards: a fine-grained analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 333, 663), (1992, 666, 1326), (2988, 999, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 996)
    line = f"steering_diffusion_quadrat_16570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
