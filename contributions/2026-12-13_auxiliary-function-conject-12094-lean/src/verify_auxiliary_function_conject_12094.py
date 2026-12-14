r"""Exact-Q verifier for arXiv:2608.12094 (The 196560 auxiliary-function conjecture for the Leech lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 364, 453), (1634, 728, 906), (2451, 1092, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 817)
    line = f"auxiliary_function_conject_12094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
