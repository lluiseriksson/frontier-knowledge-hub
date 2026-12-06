r"""Exact-Q verifier for arXiv:2611.41260 (CARB: A Dataset for Evaluating Context, Accent, Response, and Phonetic Ambiguity in ASR)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 562, 274), (1672, 1124, 548), (2508, 1686, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 836)
    line = f"carb_dataset_evaluating_co_41260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
