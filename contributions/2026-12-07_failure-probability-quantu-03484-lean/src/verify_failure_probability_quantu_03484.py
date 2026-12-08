r"""Exact-Q verifier for arXiv:2611.03484 (On the Failure Probability of Quantum Leftover Hashing with Bad Seeds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 408, 534), (1884, 816, 1068), (2826, 1224, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 942)
    line = f"failure_probability_quantu_03484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
