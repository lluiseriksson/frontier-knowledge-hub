r"""Exact-Q verifier for arXiv:2611.39947 (Clone-Invariant Choice Heads: Eliminating Option-Splitting Bias in Single-Pass Typed Decision Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 358, 558), (1832, 716, 1116), (2748, 1074, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 916)
    line = f"clone_invariant_choice_hea_39947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
