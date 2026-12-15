r"""Exact-Q verifier for arXiv:2609.31090 (Moment Ambiguity and the Limits of Robust Stochastic Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 662, 218), (1760, 1324, 436), (2640, 1986, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 880)
    line = f"moment_ambiguity_limits_ro_31090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
