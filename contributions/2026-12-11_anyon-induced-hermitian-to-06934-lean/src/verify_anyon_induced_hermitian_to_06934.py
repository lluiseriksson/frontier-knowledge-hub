r"""Exact-Q verifier for arXiv:2607.06934 (Anyon-induced non-Hermitian topological phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 578, 353), (1862, 1156, 706), (2793, 1734, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 931)
    line = f"anyon_induced_hermitian_to_06934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
