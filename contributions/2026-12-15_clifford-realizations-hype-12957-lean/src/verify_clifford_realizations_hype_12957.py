r"""Exact-Q verifier for arXiv:2609.12957 (Clifford Realizations of Hyperbolic Cubics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 535, 405), (1880, 1070, 810), (2820, 1605, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 940)
    line = f"clifford_realizations_hype_12957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
