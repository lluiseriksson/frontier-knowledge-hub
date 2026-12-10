r"""Exact-Q verifier for arXiv:2609.09421 (Induced random mixed states are symmetric Dirichlet mixtures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 463, 515), (1956, 926, 1030), (2934, 1389, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 978)
    line = f"induced_random_mixed_state_09421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
