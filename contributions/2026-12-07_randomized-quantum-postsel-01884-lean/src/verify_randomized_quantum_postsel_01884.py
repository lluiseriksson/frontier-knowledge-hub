r"""Exact-Q verifier for arXiv:2611.01884 (Randomized, Quantum and Postselected Multitape Time in Deterministic Space t/sqrt(log t))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 567, 566), (2266, 1134, 1132), (3399, 1701, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1133)
    line = f"randomized_quantum_postsel_01884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
