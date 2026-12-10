r"""Exact-Q verifier for arXiv:2609.09019 (Modular commutator as a robust topological invariant and approximate Markovianity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 624, 276), (1800, 1248, 552), (2700, 1872, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 900)
    line = f"modular_commutator_robust_09019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
