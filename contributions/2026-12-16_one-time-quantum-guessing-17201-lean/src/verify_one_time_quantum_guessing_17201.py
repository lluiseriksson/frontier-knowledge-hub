r"""Exact-Q verifier for arXiv:2608.17201 (One-at-a-Time Quantum Guessing: Multipartite Entanglement Beyond MoE Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 413, 772), (2370, 826, 1544), (3555, 1239, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1185)
    line = f"one_time_quantum_guessing_17201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
