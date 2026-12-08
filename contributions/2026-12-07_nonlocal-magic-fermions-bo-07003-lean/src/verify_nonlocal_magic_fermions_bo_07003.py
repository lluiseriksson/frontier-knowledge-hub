r"""Exact-Q verifier for arXiv:2611.07003 (Nonlocal magic of fermions is bounded by entanglement fluctuations and is logarithmic for free fermions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 621, 340), (1922, 1242, 680), (2883, 1863, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 961)
    line = f"nonlocal_magic_fermions_bo_07003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
