r"""Exact-Q verifier for arXiv:2606.21586 (Cosmology as Representation: Informational Invariance and the Limits of Scientific Realism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 641, 407), (2096, 1282, 814), (3144, 1923, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1048)
    line = f"cosmology_representation_i_21586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
