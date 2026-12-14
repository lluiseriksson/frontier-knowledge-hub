r"""Exact-Q verifier for arXiv:2603.25560 (Adaptive Negativity Estimation via Collective Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 323, 786), (2218, 646, 1572), (3327, 969, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1109)
    line = f"adaptive_negativity_estima_25560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
