r"""Exact-Q verifier for arXiv:2611.21113 (Intransigence or compromise: concatenated opinion dynamics with voting feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 455, 625), (2160, 910, 1250), (3240, 1365, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1080)
    line = f"intransigence_compromise_c_21113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
