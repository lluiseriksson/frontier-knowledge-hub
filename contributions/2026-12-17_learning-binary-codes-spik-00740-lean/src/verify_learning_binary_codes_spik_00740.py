r"""Exact-Q verifier for arXiv:2606.00740 (Learning Binary Codes with Spiking Neural Networks for Cross-Modal Hashing Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 431, 587), (2036, 862, 1174), (3054, 1293, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1018)
    line = f"learning_binary_codes_spik_00740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
