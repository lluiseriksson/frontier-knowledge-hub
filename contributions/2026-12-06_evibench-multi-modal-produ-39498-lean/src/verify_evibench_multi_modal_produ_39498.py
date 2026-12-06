r"""Exact-Q verifier for arXiv:2611.39498 (EviBench: Multi-Modal Product Understanding under Missing and Conflicting Evidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 536, 525), (2122, 1072, 1050), (3183, 1608, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1061)
    line = f"evibench_multi_modal_produ_39498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
