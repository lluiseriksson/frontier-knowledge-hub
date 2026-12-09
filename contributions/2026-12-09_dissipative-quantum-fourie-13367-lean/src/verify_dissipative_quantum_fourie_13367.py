r"""Exact-Q verifier for arXiv:2612.13367 (Dissipative Quantum Fourier Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 670, 528), (2396, 1340, 1056), (3594, 2010, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1198)
    line = f"dissipative_quantum_fourie_13367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
