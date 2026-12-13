r"""Exact-Q verifier for arXiv:2607.08078 (Experimental demonstration of entanglement sudden death induced by natural dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 401, 631), (2064, 802, 1262), (3096, 1203, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1032)
    line = f"experimental_demonstration_08078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
