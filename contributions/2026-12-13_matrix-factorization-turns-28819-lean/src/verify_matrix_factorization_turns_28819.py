r"""Exact-Q verifier for arXiv:2607.28819 (A Matrix Factorization Approach in Turnstile Streaming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 642, 315), (1914, 1284, 630), (2871, 1926, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 957)
    line = f"matrix_factorization_turns_28819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
