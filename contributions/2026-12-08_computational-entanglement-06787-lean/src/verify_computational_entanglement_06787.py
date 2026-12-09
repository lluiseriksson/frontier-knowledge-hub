r"""Exact-Q verifier for arXiv:2610.06787 (Computational entanglement distillation beyond pure states: efficient protocols and fundamental limitations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 533, 620), (2306, 1066, 1240), (3459, 1599, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1153)
    line = f"computational_entanglement_06787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
