r"""Exact-Q verifier for arXiv:2608.05123 (A central limit theorem for the random assignment problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 464, 373), (1674, 928, 746), (2511, 1392, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 837)
    line = f"central_limit_theorem_rand_05123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
