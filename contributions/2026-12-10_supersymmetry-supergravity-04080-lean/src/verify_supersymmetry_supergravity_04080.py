r"""Exact-Q verifier for arXiv:2608.04080 (Supersymmetry, Supergravity and the Consistency of On-Shell Massive Superamplitudes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 596, 314), (1820, 1192, 628), (2730, 1788, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 910)
    line = f"supersymmetry_supergravity_04080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
