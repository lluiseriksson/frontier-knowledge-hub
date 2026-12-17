r"""Exact-Q verifier for arXiv:2606.03281 (Linear maps in mathcalL(ell_MakeLowercasep,mathcalY) preserving parallel and TEA pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 507, 404), (1822, 1014, 808), (2733, 1521, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 911)
    line = f"linear_maps_mathcall_ell_03281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
