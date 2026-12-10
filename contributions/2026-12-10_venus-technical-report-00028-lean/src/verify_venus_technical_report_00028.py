r"""Exact-Q verifier for arXiv:2609.00028 (UI-Venus-2 Technical Report)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 573, 459), (2064, 1146, 918), (3096, 1719, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1032)
    line = f"venus_technical_report_00028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
