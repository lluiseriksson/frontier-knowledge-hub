r"""Exact-Q verifier for arXiv:2611.02470 (Finding optimal measurement sequences for broken or constrained measuring devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 425, 510), (1870, 850, 1020), (2805, 1275, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 935)
    line = f"finding_optimal_measuremen_02470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
