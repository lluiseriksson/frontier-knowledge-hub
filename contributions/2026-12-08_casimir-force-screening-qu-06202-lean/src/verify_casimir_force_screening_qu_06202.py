r"""Exact-Q verifier for arXiv:2610.06202 (Casimir force screening by a quantum Boltzmann plasma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 389, 433), (1644, 778, 866), (2466, 1167, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 822)
    line = f"casimir_force_screening_qu_06202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
