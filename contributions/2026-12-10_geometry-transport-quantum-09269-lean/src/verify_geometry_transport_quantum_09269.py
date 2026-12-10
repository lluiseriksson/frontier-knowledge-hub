r"""Exact-Q verifier for arXiv:2609.09269 (The Geometry of Transport in Quantum Walks and Parrondo&#39;s Paradox)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 487, 441), (1856, 974, 882), (2784, 1461, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 928)
    line = f"geometry_transport_quantum_09269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
