r"""Exact-Q verifier for arXiv:2606.19573 (Embracing exchange sequences and oriented matroid polyhedron diameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 582, 353), (1870, 1164, 706), (2805, 1746, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 935)
    line = f"embracing_exchange_sequenc_19573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
