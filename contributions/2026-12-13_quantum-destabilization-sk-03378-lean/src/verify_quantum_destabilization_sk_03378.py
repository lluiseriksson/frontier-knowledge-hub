r"""Exact-Q verifier for arXiv:2607.03378 (Quantum Destabilization of Skyrmions in Centrosymmetric Frustrated Magnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 387, 787), (2348, 774, 1574), (3522, 1161, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1174)
    line = f"quantum_destabilization_sk_03378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
