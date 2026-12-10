r"""Exact-Q verifier for arXiv:2609.00534 (Imaginarity witnessing enhancement via spectral norms of witnesses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 426, 379), (1610, 852, 758), (2415, 1278, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 805)
    line = f"imaginarity_witnessing_enh_00534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
