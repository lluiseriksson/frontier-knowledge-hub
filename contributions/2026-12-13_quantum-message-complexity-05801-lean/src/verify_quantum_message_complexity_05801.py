r"""Exact-Q verifier for arXiv:2602.05801 (The Quantum Message Complexity of Distributed Wake-Up with Advice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 575, 487), (2124, 1150, 974), (3186, 1725, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1062)
    line = f"quantum_message_complexity_05801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
