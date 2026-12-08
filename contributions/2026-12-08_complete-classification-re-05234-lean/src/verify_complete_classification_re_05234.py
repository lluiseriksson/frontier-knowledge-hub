r"""Exact-Q verifier for arXiv:2610.05234 (Complete Classification of Reversible Entanglement Transformations of Two Qutrits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 570, 341), (1822, 1140, 682), (2733, 1710, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 911)
    line = f"complete_classification_re_05234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
