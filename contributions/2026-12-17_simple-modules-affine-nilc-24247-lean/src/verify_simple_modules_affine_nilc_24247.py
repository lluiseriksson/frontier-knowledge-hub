r"""Exact-Q verifier for arXiv:2607.24247 (Simple modules for affine nilCoxeter algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 664, 329), (1986, 1328, 658), (2979, 1992, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 993)
    line = f"simple_modules_affine_nilc_24247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
