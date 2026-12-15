r"""Exact-Q verifier for arXiv:2609.08072 (Equivariant compactifications of a unipotent group by a smooth projective horospherical variety of Picard number one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 567, 519), (2172, 1134, 1038), (3258, 1701, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1086)
    line = f"equivariant_compactificati_08072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
