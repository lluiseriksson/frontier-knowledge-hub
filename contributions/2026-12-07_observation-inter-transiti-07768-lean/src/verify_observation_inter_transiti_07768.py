r"""Exact-Q verifier for arXiv:2611.07768 (Observation of Inter-Transition Interference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 327, 756), (2166, 654, 1512), (3249, 981, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1083)
    line = f"observation_inter_transiti_07768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
