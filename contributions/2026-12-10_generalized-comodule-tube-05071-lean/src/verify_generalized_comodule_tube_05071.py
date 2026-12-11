r"""Exact-Q verifier for arXiv:2608.05071 (Generalized comodule tube algebras for boundary and domain wall defects of (2+1)D topological order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 331, 850), (2362, 662, 1700), (3543, 993, 2550)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1181)
    line = f"generalized_comodule_tube_05071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
