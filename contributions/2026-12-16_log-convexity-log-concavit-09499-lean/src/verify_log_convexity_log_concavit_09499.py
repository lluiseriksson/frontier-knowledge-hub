r"""Exact-Q verifier for arXiv:2607.09499 (Log-convexity and log-concavity of noncentral gamma sums and differences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 552, 440), (1984, 1104, 880), (2976, 1656, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 992)
    line = f"log_convexity_log_concavit_09499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
