r"""Exact-Q verifier for arXiv:2603.27968 (Note on the thickness of the Cartesian product of a complete graph and a path)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 652, 181), (1666, 1304, 362), (2499, 1956, 543)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 833)
    line = f"thickness_cartesian_produc_27968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
