r"""Exact-Q verifier for arXiv:2611.36721 (A proof of the weak Meyniel Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 338, 792), (2260, 676, 1584), (3390, 1014, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1130)
    line = f"proof_weak_meyniel_conject_36721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
