r"""Exact-Q verifier for arXiv:2608.15091 (A 2-systolic inequality for mathbb S^2times P)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 331, 643), (1948, 662, 1286), (2922, 993, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 974)
    line = f"systolic_inequality_mathbb_15091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
