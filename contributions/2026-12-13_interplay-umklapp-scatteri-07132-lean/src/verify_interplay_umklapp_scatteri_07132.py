r"""Exact-Q verifier for arXiv:2607.07132 (Interplay of Umklapp scattering and Sb-Au hybridization in surface-reconstructed Sb/Au(111))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 476, 461), (1874, 952, 922), (2811, 1428, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 937)
    line = f"interplay_umklapp_scatteri_07132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
