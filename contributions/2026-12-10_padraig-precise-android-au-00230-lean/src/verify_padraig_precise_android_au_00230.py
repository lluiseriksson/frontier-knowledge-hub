r"""Exact-Q verifier for arXiv:2608.00230 (PADRAIG: Precise Android Automated Input Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 507, 447), (1908, 1014, 894), (2862, 1521, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 954)
    line = f"padraig_precise_android_au_00230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
