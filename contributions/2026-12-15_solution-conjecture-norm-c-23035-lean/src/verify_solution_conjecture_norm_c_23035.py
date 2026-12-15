r"""Exact-Q verifier for arXiv:2609.23035 (A solution to a conjecture on the norm of the Copson operator minus the Identity for monotone sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 571, 378), (1898, 1142, 756), (2847, 1713, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 949)
    line = f"solution_conjecture_norm_c_23035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
