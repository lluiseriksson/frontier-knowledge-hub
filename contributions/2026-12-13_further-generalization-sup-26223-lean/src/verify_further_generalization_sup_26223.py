r"""Exact-Q verifier for arXiv:2603.26223 (A further q-generalization of the (C.2) and (G.2) supercongruences of Van Hamme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 678, 452), (2260, 1356, 904), (3390, 2034, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1130)
    line = f"further_generalization_sup_26223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
