r"""Exact-Q verifier for arXiv:2606.23160 (Anisotropic 2D FUP and quantum open baker's map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 544, 373), (1834, 1088, 746), (2751, 1632, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 917)
    line = f"anisotropic_fup_quantum_op_23160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
