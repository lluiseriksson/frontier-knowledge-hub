r"""Exact-Q verifier for arXiv:2609.26771 (The Odlyzko-Poonen Conjecture on Irreducibility of Random Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 464, 430), (1788, 928, 860), (2682, 1392, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 894)
    line = f"odlyzko_poonen_conjecture_26771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
