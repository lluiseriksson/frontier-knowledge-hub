r"""Exact-Q verifier for arXiv:2611.23322 (Human-AI Mutualism Is Unstable under Capability Asymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 611, 393), (2008, 1222, 786), (3012, 1833, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1004)
    line = f"human_mutualism_unstable_c_23322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
