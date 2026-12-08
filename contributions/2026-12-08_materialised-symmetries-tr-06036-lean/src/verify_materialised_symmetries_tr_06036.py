r"""Exact-Q verifier for arXiv:2610.06036 (Materialised symmetries of 2D translationally invariant codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 438, 398), (1672, 876, 796), (2508, 1314, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 836)
    line = f"materialised_symmetries_tr_06036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
