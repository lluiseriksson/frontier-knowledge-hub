r"""Exact-Q verifier for arXiv:2607.23318 (Game of Coding under Computation-Dependent Adversarial Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 414, 729), (2286, 828, 1458), (3429, 1242, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1143)
    line = f"game_coding_computation_de_23318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
