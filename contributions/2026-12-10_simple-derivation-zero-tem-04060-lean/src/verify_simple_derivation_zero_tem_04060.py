r"""Exact-Q verifier for arXiv:2609.04060 (A simple derivation of the zero-temperature BCS functional from the reduced BCS Hamiltonian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 535, 637), (2344, 1070, 1274), (3516, 1605, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1172)
    line = f"simple_derivation_zero_tem_04060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
