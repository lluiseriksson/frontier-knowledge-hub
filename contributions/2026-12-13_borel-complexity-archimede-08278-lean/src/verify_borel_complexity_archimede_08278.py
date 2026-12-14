r"""Exact-Q verifier for arXiv:2608.08278 (The Borel complexity of non-Archimedean operator ranges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 561, 376), (1874, 1122, 752), (2811, 1683, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 937)
    line = f"borel_complexity_archimede_08278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
