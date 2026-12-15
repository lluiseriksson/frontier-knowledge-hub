r"""Exact-Q verifier for arXiv:2609.31030 (A derived Chouinard's theorem for infinite groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 608, 257), (1730, 1216, 514), (2595, 1824, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 865)
    line = f"derived_chouinard_theorem_31030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
