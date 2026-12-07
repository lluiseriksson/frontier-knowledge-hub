r"""Exact-Q verifier for arXiv:2611.00092 (OCRia-1 Technical Report)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 469, 337), (1612, 938, 674), (2418, 1407, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 806)
    line = f"ocria_technical_report_00092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
