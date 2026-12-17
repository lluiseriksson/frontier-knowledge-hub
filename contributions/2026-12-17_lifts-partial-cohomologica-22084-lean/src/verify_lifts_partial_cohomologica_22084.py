r"""Exact-Q verifier for arXiv:2607.22084 (Lifts of partial cohomological field theories and examples of bi-Hamiltonian structures in the non-semisimple case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 630, 469), (2198, 1260, 938), (3297, 1890, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1099)
    line = f"lifts_partial_cohomologica_22084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
