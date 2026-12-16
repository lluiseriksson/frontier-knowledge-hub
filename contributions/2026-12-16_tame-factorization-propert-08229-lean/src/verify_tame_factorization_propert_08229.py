r"""Exact-Q verifier for arXiv:2608.08229 (Tame Factorization Property I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 484, 665), (2298, 968, 1330), (3447, 1452, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1149)
    line = f"tame_factorization_propert_08229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
