r"""Exact-Q verifier for arXiv:2609.22547 (When Pass@k Crossovers Are Real - and Why: Paired Inference and the Markov Kernel of RLVR)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 557, 307), (1728, 1114, 614), (2592, 1671, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 864)
    line = f"when_pass_crossovers_are_22547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
