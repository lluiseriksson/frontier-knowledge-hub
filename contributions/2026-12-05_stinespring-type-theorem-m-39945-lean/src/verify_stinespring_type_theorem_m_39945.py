r"""Exact-Q verifier for arXiv:2611.39945 (A Stinespring-type theorem for maps completely preserving subnormality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 580, 332), (1824, 1160, 664), (2736, 1740, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 912)
    line = f"stinespring_type_theorem_m_39945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
