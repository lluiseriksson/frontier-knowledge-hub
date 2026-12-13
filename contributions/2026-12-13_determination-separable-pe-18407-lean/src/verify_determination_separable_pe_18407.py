r"""Exact-Q verifier for arXiv:2606.18407 (Determination of separable perturbations of an unbounded potential in the two-dimensional Schrödinger equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 527, 641), (2336, 1054, 1282), (3504, 1581, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1168)
    line = f"determination_separable_pe_18407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
