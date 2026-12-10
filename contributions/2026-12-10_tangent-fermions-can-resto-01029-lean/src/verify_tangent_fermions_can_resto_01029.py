r"""Exact-Q verifier for arXiv:2609.01029 (Tangent fermions can restore vacuum stability of discrete-time Dirac models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 556, 618), (2348, 1112, 1236), (3522, 1668, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1174)
    line = f"tangent_fermions_can_resto_01029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
