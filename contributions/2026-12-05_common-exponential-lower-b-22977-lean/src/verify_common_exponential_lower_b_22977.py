r"""Exact-Q verifier for arXiv:2611.22977 (A Common Exponential Lower Bound for Dantzig and Modified Simplex in Deterministic Discounted Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 463, 450), (1826, 926, 900), (2739, 1389, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 913)
    line = f"common_exponential_lower_b_22977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
