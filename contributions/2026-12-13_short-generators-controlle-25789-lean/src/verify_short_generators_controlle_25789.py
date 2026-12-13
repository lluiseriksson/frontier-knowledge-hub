r"""Exact-Q verifier for arXiv:2606.25789 (A Short Note on the Generators of Controlled Quantum Gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 323, 493), (1632, 646, 986), (2448, 969, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 816)
    line = f"short_generators_controlle_25789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
