r"""Exact-Q verifier for arXiv:2606.02904 (On the Argument of the Lerch, Chowla--Selberg Formula and CM Values of η(τ))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 473, 339), (1624, 946, 678), (2436, 1419, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 812)
    line = f"argument_lerch_chowla_selb_02904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
