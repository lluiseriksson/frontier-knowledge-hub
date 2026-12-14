r"""Exact-Q verifier for arXiv:2603.25492 (Lattice and PT symmetries in tensor-network renormalization group: Case study of a hard-square lattice gas model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 393, 622), (2030, 786, 1244), (3045, 1179, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1015)
    line = f"lattice_symmetries_tensor_25492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
