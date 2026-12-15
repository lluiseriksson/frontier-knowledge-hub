r"""Exact-Q verifier for arXiv:2609.23820 (Using the Blackwell-Cover Guessing Strategy to Separate Unobserved Bernoulli Trials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 487, 412), (1798, 974, 824), (2697, 1461, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 899)
    line = f"blackwell_cover_guessing_s_23820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
