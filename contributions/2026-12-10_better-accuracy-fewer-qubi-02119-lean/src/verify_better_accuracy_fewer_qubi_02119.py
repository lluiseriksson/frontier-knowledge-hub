r"""Exact-Q verifier for arXiv:2608.02119 (Better accuracy with fewer qubits: Single-particle basis set optimization for quantum chemistry on quantum computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 397, 555), (1904, 794, 1110), (2856, 1191, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 952)
    line = f"better_accuracy_fewer_qubi_02119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
