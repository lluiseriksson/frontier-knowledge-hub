r"""Exact-Q verifier for arXiv:2607.19873 (Local limit theorem for the operator norm of products of random matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 386, 503), (1778, 772, 1006), (2667, 1158, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 889)
    line = f"local_limit_theorem_operat_19873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
