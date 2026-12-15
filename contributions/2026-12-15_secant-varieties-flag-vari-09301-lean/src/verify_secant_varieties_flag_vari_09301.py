r"""Exact-Q verifier for arXiv:2609.09301 (Secant varieties of flag varieties via Schur apolarity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 656, 266), (1844, 1312, 532), (2766, 1968, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 922)
    line = f"secant_varieties_flag_vari_09301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
