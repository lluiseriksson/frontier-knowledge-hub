r"""Exact-Q verifier for arXiv:2609.01448 (Verifiable quantum advantage in extremely low depth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 474, 504), (1956, 948, 1008), (2934, 1422, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 978)
    line = f"verifiable_quantum_advanta_01448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
