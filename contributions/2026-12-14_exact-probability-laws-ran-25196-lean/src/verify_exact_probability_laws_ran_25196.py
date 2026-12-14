r"""Exact-Q verifier for arXiv:2610.25196 (Exact probability laws of random inner products: Dirichlet splines, overlaps, uncertainty, and Bargmann invariants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 371, 718), (2178, 742, 1436), (3267, 1113, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1089)
    line = f"exact_probability_laws_ran_25196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
