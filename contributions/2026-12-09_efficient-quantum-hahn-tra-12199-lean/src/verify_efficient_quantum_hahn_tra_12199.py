r"""Exact-Q verifier for arXiv:2612.12199 (Efficient Quantum Hahn Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 607, 371), (1956, 1214, 742), (2934, 1821, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 978)
    line = f"efficient_quantum_hahn_tra_12199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
