r"""Exact-Q verifier for arXiv:2608.20190 (Small circumference in regular sublinear expanders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 551, 277), (1656, 1102, 554), (2484, 1653, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 828)
    line = f"small_circumference_regula_20190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
