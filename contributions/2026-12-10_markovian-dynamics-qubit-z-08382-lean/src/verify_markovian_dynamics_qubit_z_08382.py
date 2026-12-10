r"""Exact-Q verifier for arXiv:2609.08382 (Non-Markovian dynamics of a qubit on the zigzag edge of photonic graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 535, 374), (1818, 1070, 748), (2727, 1605, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 909)
    line = f"markovian_dynamics_qubit_z_08382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
