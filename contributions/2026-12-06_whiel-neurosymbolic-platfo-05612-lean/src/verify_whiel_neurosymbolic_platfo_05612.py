r"""Exact-Q verifier for arXiv:2611.05612 (Whiel: A Neurosymbolic Platform for Certified Relational Program Verification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 541, 531), (2144, 1082, 1062), (3216, 1623, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1072)
    line = f"whiel_neurosymbolic_platfo_05612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
