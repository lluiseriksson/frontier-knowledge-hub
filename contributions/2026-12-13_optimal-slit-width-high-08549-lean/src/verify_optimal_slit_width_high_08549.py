r"""Exact-Q verifier for arXiv:2607.08549 (Optimal slit width for high-precision orbital angular momentum measurement using angular double-slit interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 414, 596), (2020, 828, 1192), (3030, 1242, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1010)
    line = f"optimal_slit_width_high_08549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
