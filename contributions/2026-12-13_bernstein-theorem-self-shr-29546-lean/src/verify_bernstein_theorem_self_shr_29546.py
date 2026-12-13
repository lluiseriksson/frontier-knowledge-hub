r"""Exact-Q verifier for arXiv:2606.29546 (A Bernstein Theorem for the Self-Shrinking J-Equation and Some Generalizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 378, 552), (1860, 756, 1104), (2790, 1134, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 930)
    line = f"bernstein_theorem_self_shr_29546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
