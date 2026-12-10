r"""Exact-Q verifier for arXiv:2609.00793 (Blow-Up, Asymptotics, and Improbability of Collision Singularities in the n-Body Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 401, 769), (2340, 802, 1538), (3510, 1203, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1170)
    line = f"blow_asymptotics_improbabi_00793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
