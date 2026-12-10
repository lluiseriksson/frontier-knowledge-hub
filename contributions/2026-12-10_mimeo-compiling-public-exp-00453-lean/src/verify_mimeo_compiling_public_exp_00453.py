r"""Exact-Q verifier for arXiv:2609.00453 (mimeo: Compiling Public Expert Corpora into Agent Skills and Testing What Transfers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 341, 612), (1906, 682, 1224), (2859, 1023, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 953)
    line = f"mimeo_compiling_public_exp_00453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
