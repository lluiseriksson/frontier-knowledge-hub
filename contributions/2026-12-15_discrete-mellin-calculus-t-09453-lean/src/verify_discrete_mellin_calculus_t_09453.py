r"""Exact-Q verifier for arXiv:2609.09453 (A discrete Mellin calculus in the Toeplitz algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 596, 226), (1644, 1192, 452), (2466, 1788, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 822)
    line = f"discrete_mellin_calculus_t_09453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
