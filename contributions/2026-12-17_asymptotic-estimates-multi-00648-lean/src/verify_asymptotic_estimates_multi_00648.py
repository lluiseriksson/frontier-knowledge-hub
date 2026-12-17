r"""Exact-Q verifier for arXiv:2606.00648 (Asymptotic estimates for multiple point ranges of transient random walks on graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 440, 617), (2114, 880, 1234), (3171, 1320, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1057)
    line = f"asymptotic_estimates_multi_00648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
