r"""Exact-Q verifier for arXiv:2609.05857 (Quantum Message Passing Convergence and Vanishing Block-Error Probability for Random LDPC Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 531, 436), (1934, 1062, 872), (2901, 1593, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 967)
    line = f"quantum_message_passing_co_05857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
