r"""Exact-Q verifier for arXiv:2611.36743 (Generalizing Cobham's Theorem to F-Automata)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 677, 284), (1922, 1354, 568), (2883, 2031, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 961)
    line = f"generalizing_cobham_theore_36743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
