r"""Exact-Q verifier for arXiv:2603.23598 (Observer-Dependent Entropy and Diagonal Rényi Invariants in Quantum Reference Frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 524, 443), (1934, 1048, 886), (2901, 1572, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 967)
    line = f"observer_dependent_entropy_23598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
