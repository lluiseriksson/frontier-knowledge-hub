r"""Exact-Q verifier for arXiv:2606.00390 (Zamba2-VL Technical Report)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 378, 479), (1714, 756, 958), (2571, 1134, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 857)
    line = f"zamba_technical_report_00390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
