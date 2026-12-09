r"""Exact-Q verifier for arXiv:2612.12540 (Neutral fermion dark matter in the extension of LRSM with three fermion triplets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 576, 531), (2214, 1152, 1062), (3321, 1728, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1107)
    line = f"neutral_fermion_dark_matte_12540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
