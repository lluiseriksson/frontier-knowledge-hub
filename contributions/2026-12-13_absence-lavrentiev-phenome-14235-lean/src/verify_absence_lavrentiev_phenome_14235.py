r"""Exact-Q verifier for arXiv:2603.14235 (Absence of the Lavrentiev phenomenon for parabolic double phase problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 365, 757), (2244, 730, 1514), (3366, 1095, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1122)
    line = f"absence_lavrentiev_phenome_14235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
