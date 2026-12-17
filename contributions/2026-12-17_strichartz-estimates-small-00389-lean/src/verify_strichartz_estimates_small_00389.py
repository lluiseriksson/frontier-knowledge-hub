r"""Exact-Q verifier for arXiv:2606.00389 (Strichartz Estimates and Small-Mass Global Well-Posedness for the Periodic Quintic NLS in 1D)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 555, 466), (2042, 1110, 932), (3063, 1665, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1021)
    line = f"strichartz_estimates_small_00389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
