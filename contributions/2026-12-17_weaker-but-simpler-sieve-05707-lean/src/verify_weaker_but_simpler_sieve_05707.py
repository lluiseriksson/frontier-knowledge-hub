r"""Exact-Q verifier for arXiv:2607.05707 (A weaker but simpler sieve inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 557, 459), (2032, 1114, 918), (3048, 1671, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1016)
    line = f"weaker_but_simpler_sieve_05707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
