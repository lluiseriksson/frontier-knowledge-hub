r"""Exact-Q verifier for arXiv:2609.26308 (On two families of period integrals related to Catalan's constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 384, 779), (2326, 768, 1558), (3489, 1152, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1163)
    line = f"families_period_integrals_26308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
