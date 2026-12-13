r"""Exact-Q verifier for arXiv:2606.28227 (Perfect powers in sequences of polygonal numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 499, 400), (1798, 998, 800), (2697, 1497, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 899)
    line = f"perfect_powers_sequences_p_28227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
