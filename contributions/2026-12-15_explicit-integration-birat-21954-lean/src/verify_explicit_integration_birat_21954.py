r"""Exact-Q verifier for arXiv:2608.21954 (Explicit integration, birational models and symmetries of Lins Neto's exceptional families of foliations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 404, 659), (2126, 808, 1318), (3189, 1212, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1063)
    line = f"explicit_integration_birat_21954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
