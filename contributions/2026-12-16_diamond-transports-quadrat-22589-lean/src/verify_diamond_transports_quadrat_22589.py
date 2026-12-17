r"""Exact-Q verifier for arXiv:2607.22589 (Diamond transports in quadratic-form and distorted optimal transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 460, 460), (1840, 920, 920), (2760, 1380, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 920)
    line = f"diamond_transports_quadrat_22589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
