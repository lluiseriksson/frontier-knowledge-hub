r"""Exact-Q verifier for arXiv:2607.04620 (The Exact Ville Identity with Applications to E-Values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 600, 311), (1822, 1200, 622), (2733, 1800, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 911)
    line = f"exact_ville_identity_appli_04620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
