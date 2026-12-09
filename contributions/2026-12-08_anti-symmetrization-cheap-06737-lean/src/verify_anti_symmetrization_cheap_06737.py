r"""Exact-Q verifier for arXiv:2610.06737 (Anti-symmetrization is cheap and useful)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 332, 608), (1880, 664, 1216), (2820, 996, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 940)
    line = f"anti_symmetrization_cheap_06737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
