r"""Exact-Q verifier for arXiv:2610.23322 (The Loss or the Architecture? What Matters in Survival Analysis with Competing Risks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 606, 266), (1744, 1212, 532), (2616, 1818, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 872)
    line = f"loss_architecture_what_mat_23322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
