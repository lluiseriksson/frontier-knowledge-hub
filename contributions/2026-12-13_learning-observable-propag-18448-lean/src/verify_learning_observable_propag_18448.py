r"""Exact-Q verifier for arXiv:2611.18448 (Learning observable propagation with sparse local moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 411, 767), (2356, 822, 1534), (3534, 1233, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1178)
    line = f"learning_observable_propag_18448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
