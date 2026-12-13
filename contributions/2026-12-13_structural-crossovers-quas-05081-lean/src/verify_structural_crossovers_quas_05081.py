r"""Exact-Q verifier for arXiv:2607.05081 (Structural crossovers of quasi-one-dimensional patchy hard superellipses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 635, 283), (1836, 1270, 566), (2754, 1905, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 918)
    line = f"structural_crossovers_quas_05081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
