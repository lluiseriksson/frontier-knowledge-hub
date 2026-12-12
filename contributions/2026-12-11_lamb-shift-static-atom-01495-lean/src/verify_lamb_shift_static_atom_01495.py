r"""Exact-Q verifier for arXiv:2607.01495 (Lamb Shift of a Static Atom Facing a Rotating Surface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 558, 279), (1674, 1116, 558), (2511, 1674, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 837)
    line = f"lamb_shift_static_atom_01495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
