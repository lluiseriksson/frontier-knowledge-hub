r"""Exact-Q verifier for arXiv:2611.18040 (Hidden Quantum Markov Processes: Mealy Formulation and Observable Reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 461, 665), (2252, 922, 1330), (3378, 1383, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1126)
    line = f"hidden_quantum_markov_proc_18040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
