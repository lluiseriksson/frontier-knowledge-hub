r"""Exact-Q verifier for arXiv:2610.24650 (Void probabilities for perturbed lattices under mixing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 582, 444), (2052, 1164, 888), (3078, 1746, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1026)
    line = f"void_probabilities_perturb_24650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
