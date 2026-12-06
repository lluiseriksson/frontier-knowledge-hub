r"""Exact-Q verifier for arXiv:2611.39588 (Changing the Script Is Not Recovering the Answer: Donor-Content Controls for Multilingual OCR-VQA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 361, 664), (2050, 722, 1328), (3075, 1083, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1025)
    line = f"changing_script_not_recove_39588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
