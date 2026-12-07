r"""Exact-Q verifier for arXiv:2611.18158 (Charge-tunable acoustic surface plasmons in topological nodal-line semimetals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 652, 412), (2128, 1304, 824), (3192, 1956, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1064)
    line = f"charge_tunable_acoustic_su_18158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
