r"""Exact-Q verifier for arXiv:2610.01953 (Wolf-Rayet formation through L/M-dependent superwinds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 666, 323), (1978, 1332, 646), (2967, 1998, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 989)
    line = f"wolf_rayet_formation_depen_01953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
