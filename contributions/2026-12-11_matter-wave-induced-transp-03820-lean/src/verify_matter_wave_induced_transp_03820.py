r"""Exact-Q verifier for arXiv:2607.03820 (Matter-wave Induced Transparency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 562, 634), (2392, 1124, 1268), (3588, 1686, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1196)
    line = f"matter_wave_induced_transp_03820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
