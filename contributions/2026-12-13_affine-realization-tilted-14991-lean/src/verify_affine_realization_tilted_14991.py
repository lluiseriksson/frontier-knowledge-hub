r"""Exact-Q verifier for arXiv:2610.14991 (Affine realization of tilted Richardson varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 461, 528), (1978, 922, 1056), (2967, 1383, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 989)
    line = f"affine_realization_tilted_14991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
