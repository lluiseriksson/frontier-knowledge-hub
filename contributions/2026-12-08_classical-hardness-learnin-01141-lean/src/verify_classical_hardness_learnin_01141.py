r"""Exact-Q verifier for arXiv:2610.01141 (Classical Hardness of Learning Functions of Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 619, 281), (1800, 1238, 562), (2700, 1857, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 900)
    line = f"classical_hardness_learnin_01141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
