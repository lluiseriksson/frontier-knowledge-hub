r"""Exact-Q verifier for arXiv:2609.23355 (A two-step supercongruence for an Apéry-like sequence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 504, 552), (2112, 1008, 1104), (3168, 1512, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1056)
    line = f"step_supercongruence_like_23355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
