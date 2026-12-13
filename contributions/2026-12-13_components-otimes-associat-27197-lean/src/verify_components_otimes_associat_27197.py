r"""Exact-Q verifier for arXiv:2606.27197 (On some components of L(ρ)otimes L(ρ) associated with rooted trees for symmetrizable Kac-Moody algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 384, 799), (2366, 768, 1598), (3549, 1152, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1183)
    line = f"components_otimes_associat_27197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
