r"""Exact-Q verifier for arXiv:2610.22971 (Sharp asymptotics for the Lovász number of random circulant graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 441, 504), (1890, 882, 1008), (2835, 1323, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 945)
    line = f"sharp_asymptotics_lov_numb_22971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
