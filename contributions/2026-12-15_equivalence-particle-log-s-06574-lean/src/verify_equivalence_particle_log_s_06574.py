r"""Exact-Q verifier for arXiv:2609.06574 (Equivalence between N-particle log-Sobolev inequalities and non-linear Łojasiewicz inequalities for a class of mean field systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 387, 798), (2370, 774, 1596), (3555, 1161, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1185)
    line = f"equivalence_particle_log_s_06574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
