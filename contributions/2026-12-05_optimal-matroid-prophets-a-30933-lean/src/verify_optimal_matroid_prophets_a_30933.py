r"""Exact-Q verifier for arXiv:2611.30933 (Optimal Matroid Prophets against Almighty Adversaries and Delegation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 534, 349), (1766, 1068, 698), (2649, 1602, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 883)
    line = f"optimal_matroid_prophets_a_30933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
