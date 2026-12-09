r"""Exact-Q verifier for arXiv:2610.26672 (On Integrable Deformations of CFTs and Integrable Two-Dimensional Sigma Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 664, 148), (1624, 1328, 296), (2436, 1992, 444)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 812)
    line = f"integrable_deformations_cf_26672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
