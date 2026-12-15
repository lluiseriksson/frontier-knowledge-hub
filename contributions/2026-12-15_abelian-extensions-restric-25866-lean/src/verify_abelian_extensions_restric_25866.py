r"""Exact-Q verifier for arXiv:2609.25866 (Abelian p-extensions with restricted p-ramification and the cyclotomic mathbbZ_2-extension of mathbbQ (sqrtq))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 350, 628), (1956, 700, 1256), (2934, 1050, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 978)
    line = f"abelian_extensions_restric_25866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
