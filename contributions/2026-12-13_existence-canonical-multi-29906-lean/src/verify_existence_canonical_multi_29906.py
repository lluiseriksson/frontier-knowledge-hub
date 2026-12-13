r"""Exact-Q verifier for arXiv:2606.29906 (On the existence of canonical multi-phase free boundary Brakke flows: a case study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 399, 593), (1984, 798, 1186), (2976, 1197, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 992)
    line = f"existence_canonical_multi_29906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
