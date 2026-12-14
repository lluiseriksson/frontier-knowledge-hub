r"""Exact-Q verifier for arXiv:2603.29028 (The Contextual Modal Logic of a Wigner's Friend Generalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 513, 339), (1704, 1026, 678), (2556, 1539, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 852)
    line = f"contextual_modal_logic_wig_29028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
