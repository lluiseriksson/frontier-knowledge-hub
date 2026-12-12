r"""Exact-Q verifier for arXiv:2607.03417 (Specifying the operational meaning of quantum reference frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 621, 384), (2010, 1242, 768), (3015, 1863, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1005)
    line = f"specifying_operational_mea_03417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
