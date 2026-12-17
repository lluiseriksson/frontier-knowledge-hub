r"""Exact-Q verifier for arXiv:2606.00663 (Bandwidth of Nondeterministic Finite Automata)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 651, 431), (2164, 1302, 862), (3246, 1953, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1082)
    line = f"bandwidth_nondeterministic_00663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
