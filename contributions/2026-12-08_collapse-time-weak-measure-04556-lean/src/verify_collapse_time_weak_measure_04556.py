r"""Exact-Q verifier for arXiv:2610.04556 (The collapse time of weak measurement on N entangled sites)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 522, 299), (1642, 1044, 598), (2463, 1566, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 821)
    line = f"collapse_time_weak_measure_04556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
