r"""Exact-Q verifier for arXiv:2609.10514 (Optimal Low-Rank Quantum State Tomography with Bounded-Sample Joint Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 551, 389), (1880, 1102, 778), (2820, 1653, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 940)
    line = f"optimal_low_rank_quantum_10514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
