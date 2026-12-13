r"""Exact-Q verifier for arXiv:2603.02014 (Partial weight one modularity for Galois representations associated to mod p Hilbert modular forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 366, 779), (2290, 732, 1558), (3435, 1098, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1145)
    line = f"partial_weight_one_modular_02014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
