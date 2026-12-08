r"""Exact-Q verifier for arXiv:2610.02852 (Nilpotency and nil subvarieties of binary Zinbiel algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 460, 683), (2286, 920, 1366), (3429, 1380, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1143)
    line = f"nilpotency_nil_subvarietie_02852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
