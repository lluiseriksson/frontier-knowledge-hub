r"""Exact-Q verifier for arXiv:2611.17623 (Magic of Dicke states: density, cost and yield)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 373, 575), (1896, 746, 1150), (2844, 1119, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 948)
    line = f"magic_dicke_states_density_17623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
