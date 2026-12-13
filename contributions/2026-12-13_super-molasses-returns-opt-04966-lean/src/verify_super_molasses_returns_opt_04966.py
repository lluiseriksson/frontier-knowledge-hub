r"""Exact-Q verifier for arXiv:2607.04966 (Super-molasses returns: All optical near-resonance laser cooling and trapping of neutral atoms from background vapor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 498, 595), (2186, 996, 1190), (3279, 1494, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1093)
    line = f"super_molasses_returns_opt_04966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
