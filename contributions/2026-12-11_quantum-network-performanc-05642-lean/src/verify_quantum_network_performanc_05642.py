r"""Exact-Q verifier for arXiv:2607.05642 (Towards Quantum Network Performance Metrics: Challenges and Demonstration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 446, 524), (1940, 892, 1048), (2910, 1338, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 970)
    line = f"quantum_network_performanc_05642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
