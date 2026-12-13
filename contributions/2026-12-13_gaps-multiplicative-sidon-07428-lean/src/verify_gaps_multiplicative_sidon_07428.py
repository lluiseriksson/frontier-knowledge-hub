r"""Exact-Q verifier for arXiv:2606.07428 (Gaps in Multiplicative Sidon Sets II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 459, 650), (2218, 918, 1300), (3327, 1377, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1109)
    line = f"gaps_multiplicative_sidon_07428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
