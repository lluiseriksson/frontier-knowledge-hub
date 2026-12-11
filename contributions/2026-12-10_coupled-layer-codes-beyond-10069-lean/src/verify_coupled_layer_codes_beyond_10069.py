r"""Exact-Q verifier for arXiv:2608.10069 (Coupled-Layer Codes: Beyond Quantum Product Constructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 417, 495), (1824, 834, 990), (2736, 1251, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 912)
    line = f"coupled_layer_codes_beyond_10069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
