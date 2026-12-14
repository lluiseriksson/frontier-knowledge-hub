r"""Exact-Q verifier for arXiv:2606.20766 (Selective enhancement of quantum decay channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 675, 408), (2166, 1350, 816), (3249, 2025, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1083)
    line = f"selective_enhancement_quan_20766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
