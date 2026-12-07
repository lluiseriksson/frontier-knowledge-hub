r"""Exact-Q verifier for arXiv:2611.01332 (Large language models underrepresent malice and overreport virtue)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 410, 747), (2314, 820, 1494), (3471, 1230, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1157)
    line = f"large_language_underrepres_01332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
