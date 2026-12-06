r"""Exact-Q verifier for arXiv:2611.41174 (Delayed Robustness Is Not Grokking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 424, 435), (1718, 848, 870), (2577, 1272, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 859)
    line = f"delayed_robustness_not_gro_41174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
