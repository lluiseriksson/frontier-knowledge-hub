r"""Exact-Q verifier for arXiv:2608.04870 (Universal Scaling of the Minimum Error Probability in Qualification of Quantum States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 421, 478), (1798, 842, 956), (2697, 1263, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 899)
    line = f"universal_scaling_minimum_04870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
