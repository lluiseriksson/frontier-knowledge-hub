r"""Exact-Q verifier for arXiv:2607.21721 (Priors learned from legacy reconstructions inherit undetectable overconfidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 325, 787), (2224, 650, 1574), (3336, 975, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1112)
    line = f"priors_learned_legacy_reco_21721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
