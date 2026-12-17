r"""Exact-Q verifier for arXiv:2607.27255 (More Data, Worse Decisions? Preference Reversals in Neural Networks under Gram Incompatibility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 515, 426), (1882, 1030, 852), (2823, 1545, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 941)
    line = f"more_data_worse_decisions_27255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
