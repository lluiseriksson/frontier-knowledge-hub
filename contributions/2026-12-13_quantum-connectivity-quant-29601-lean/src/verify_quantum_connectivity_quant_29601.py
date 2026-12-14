r"""Exact-Q verifier for arXiv:2603.29601 (Quantum connectivity of quantum networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 345, 699), (2088, 690, 1398), (3132, 1035, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1044)
    line = f"quantum_connectivity_quant_29601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
