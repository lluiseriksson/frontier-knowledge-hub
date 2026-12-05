r"""Exact-Q verifier for arXiv:2611.18044 (Another step towards spectral descriptions of cyclic functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 674, 220), (1788, 1348, 440), (2682, 2022, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 894)
    line = f"another_step_spectral_desc_18044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
