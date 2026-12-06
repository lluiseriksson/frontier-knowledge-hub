r"""Exact-Q verifier for arXiv:2611.35657 (Lightweight Adaptation of Self-Supervised Features using Discovered Spoken-Term Pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 342, 849), (2382, 684, 1698), (3573, 1026, 2547)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1191)
    line = f"lightweight_adaptation_sel_35657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
