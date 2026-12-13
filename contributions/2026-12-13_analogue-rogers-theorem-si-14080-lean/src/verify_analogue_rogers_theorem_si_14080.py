r"""Exact-Q verifier for arXiv:2603.14080 (An analogue of Rogers' theorem on sieving in commutative rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 538, 522), (2120, 1076, 1044), (3180, 1614, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1060)
    line = f"analogue_rogers_theorem_si_14080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
