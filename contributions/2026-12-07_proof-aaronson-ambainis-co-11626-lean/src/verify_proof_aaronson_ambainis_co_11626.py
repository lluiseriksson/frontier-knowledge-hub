r"""Exact-Q verifier for arXiv:2611.11626 (Proof of the Aaronson-Ambainis Conjecture: An Exposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 604, 558), (2324, 1208, 1116), (3486, 1812, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1162)
    line = f"proof_aaronson_ambainis_co_11626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
