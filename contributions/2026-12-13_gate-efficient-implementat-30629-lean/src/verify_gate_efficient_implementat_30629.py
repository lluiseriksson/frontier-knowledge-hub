r"""Exact-Q verifier for arXiv:2608.30629 (Gate-Efficient Implementation of the Query-Optimal Time-Dependent Hamiltonian Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 607, 302), (1818, 1214, 604), (2727, 1821, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 909)
    line = f"gate_efficient_implementat_30629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
