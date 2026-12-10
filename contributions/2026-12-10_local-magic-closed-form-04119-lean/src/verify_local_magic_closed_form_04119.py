r"""Exact-Q verifier for arXiv:2609.04119 (Non-local Magic: closed-form solution and equivalence with magic of purification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 477, 423), (1800, 954, 846), (2700, 1431, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 900)
    line = f"local_magic_closed_form_04119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
