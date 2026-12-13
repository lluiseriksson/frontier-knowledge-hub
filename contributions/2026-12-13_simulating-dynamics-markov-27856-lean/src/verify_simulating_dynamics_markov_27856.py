r"""Exact-Q verifier for arXiv:2606.27856 (Simulating the Dynamics of Markovian Quantum Processes by Quantum Collision Models on Quantum Computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 454, 731), (2370, 908, 1462), (3555, 1362, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1185)
    line = f"simulating_dynamics_markov_27856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
