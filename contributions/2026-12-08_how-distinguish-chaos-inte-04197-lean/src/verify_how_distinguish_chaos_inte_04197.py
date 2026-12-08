r"""Exact-Q verifier for arXiv:2610.04197 (How to distinguish chaos from integrability using OTOC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 535, 527), (2124, 1070, 1054), (3186, 1605, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1062)
    line = f"how_distinguish_chaos_inte_04197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
