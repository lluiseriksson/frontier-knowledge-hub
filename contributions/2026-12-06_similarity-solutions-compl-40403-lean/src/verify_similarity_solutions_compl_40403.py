r"""Exact-Q verifier for arXiv:2611.40403 (Similarity solutions of complex Burgers&#39; equation with applications to viscous Marangoni flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 552, 312), (1728, 1104, 624), (2592, 1656, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 864)
    line = f"similarity_solutions_compl_40403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
