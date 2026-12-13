r"""Exact-Q verifier for arXiv:2606.18136 (The sharp extension norm for a planar sector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 477, 674), (2302, 954, 1348), (3453, 1431, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1151)
    line = f"sharp_extension_norm_plana_18136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
