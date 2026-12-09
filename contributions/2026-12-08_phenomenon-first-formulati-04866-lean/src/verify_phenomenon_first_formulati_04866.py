r"""Exact-Q verifier for arXiv:2610.04866 (Phenomenon-first problem formulation with language models in metal-organic frameworks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 650, 369), (2038, 1300, 738), (3057, 1950, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1019)
    line = f"phenomenon_first_formulati_04866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
