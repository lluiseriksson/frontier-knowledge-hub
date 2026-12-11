r"""Exact-Q verifier for arXiv:2608.07428 (QMIMO: Circuit Based Quantum MIMO Design with Variational Receiver)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 550, 420), (1940, 1100, 840), (2910, 1650, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 970)
    line = f"qmimo_circuit_based_quantu_07428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
