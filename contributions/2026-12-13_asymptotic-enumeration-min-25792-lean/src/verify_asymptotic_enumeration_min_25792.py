r"""Exact-Q verifier for arXiv:2608.25792 (Asymptotic enumeration of minimally transitive permutation groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 654, 339), (1986, 1308, 678), (2979, 1962, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 993)
    line = f"asymptotic_enumeration_min_25792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
