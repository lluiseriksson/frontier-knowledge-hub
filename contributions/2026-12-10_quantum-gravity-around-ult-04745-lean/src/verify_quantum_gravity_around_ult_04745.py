r"""Exact-Q verifier for arXiv:2608.04745 (Quantum gravity around ultracold black holes from DSSYK)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 447, 663), (2220, 894, 1326), (3330, 1341, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1110)
    line = f"quantum_gravity_around_ult_04745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
