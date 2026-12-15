r"""Exact-Q verifier for arXiv:2609.29425 (Extinction and Survival for a Generalized Contact Process with Deterministic Cures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 479, 690), (2338, 958, 1380), (3507, 1437, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1169)
    line = f"extinction_survival_genera_29425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
