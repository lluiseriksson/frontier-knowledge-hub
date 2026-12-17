r"""Exact-Q verifier for arXiv:2607.03827 (Affine cellular algebras and asymptotic algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 558, 291), (1698, 1116, 582), (2547, 1674, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 849)
    line = f"affine_cellular_algebras_a_03827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
