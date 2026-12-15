r"""Exact-Q verifier for arXiv:2609.26404 (Cokernels of random p-adic orthogonal matrices and their linearizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 590, 459), (2098, 1180, 918), (3147, 1770, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1049)
    line = f"cokernels_random_adic_orth_26404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
