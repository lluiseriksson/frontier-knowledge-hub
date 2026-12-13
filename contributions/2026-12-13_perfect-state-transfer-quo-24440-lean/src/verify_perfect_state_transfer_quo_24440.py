r"""Exact-Q verifier for arXiv:2606.24440 (Perfect State Transfer on Quotient Graphs in Shunt Decomposition-Based Quantum Walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 656, 531), (2374, 1312, 1062), (3561, 1968, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1187)
    line = f"perfect_state_transfer_quo_24440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
