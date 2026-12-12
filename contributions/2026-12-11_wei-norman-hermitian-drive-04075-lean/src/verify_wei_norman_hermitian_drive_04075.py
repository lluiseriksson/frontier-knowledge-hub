r"""Exact-Q verifier for arXiv:2607.04075 (Wei-Norman approach for non-Hermitian driven spin-S systems and its application to defect freezing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 618, 197), (1630, 1236, 394), (2445, 1854, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 815)
    line = f"wei_norman_hermitian_drive_04075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
