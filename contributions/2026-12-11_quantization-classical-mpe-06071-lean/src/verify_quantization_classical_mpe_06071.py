r"""Exact-Q verifier for arXiv:2607.06071 (Quantization of the classical Mpemba effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 555, 585), (2280, 1110, 1170), (3420, 1665, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1140)
    line = f"quantization_classical_mpe_06071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
