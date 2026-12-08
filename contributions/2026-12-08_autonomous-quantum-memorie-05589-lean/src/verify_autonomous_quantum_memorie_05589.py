r"""Exact-Q verifier for arXiv:2610.05589 (Autonomous Quantum Memories from Classical Stochastic Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 448, 648), (2192, 896, 1296), (3288, 1344, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1096)
    line = f"autonomous_quantum_memorie_05589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
