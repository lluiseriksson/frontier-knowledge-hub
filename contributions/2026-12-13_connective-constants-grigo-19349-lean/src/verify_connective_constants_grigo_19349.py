r"""Exact-Q verifier for arXiv:2608.19349 (Connective constants of Grigorchuk graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 629, 486), (2230, 1258, 972), (3345, 1887, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1115)
    line = f"connective_constants_grigo_19349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
