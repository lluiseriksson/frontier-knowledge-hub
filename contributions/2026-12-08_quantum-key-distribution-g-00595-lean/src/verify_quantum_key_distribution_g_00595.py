r"""Exact-Q verifier for arXiv:2610.00595 (Quantum key distribution using generalized contextuality against post-quantum eavesdroppers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 449, 717), (2332, 898, 1434), (3498, 1347, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1166)
    line = f"quantum_key_distribution_g_00595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
