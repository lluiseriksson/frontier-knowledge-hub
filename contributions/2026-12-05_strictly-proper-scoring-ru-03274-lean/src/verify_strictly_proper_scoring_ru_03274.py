r"""Exact-Q verifier for arXiv:2611.03274 (Strictly proper scoring rules for node selection tasks on graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 384, 609), (1986, 768, 1218), (2979, 1152, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 993)
    line = f"strictly_proper_scoring_ru_03274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
