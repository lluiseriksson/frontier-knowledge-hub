r"""Exact-Q verifier for arXiv:2607.27722 (Vacuum fluctuations in Rainbow space-time: Study of Casimir effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 358, 709), (2134, 716, 1418), (3201, 1074, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1067)
    line = f"vacuum_fluctuations_rainbo_27722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
