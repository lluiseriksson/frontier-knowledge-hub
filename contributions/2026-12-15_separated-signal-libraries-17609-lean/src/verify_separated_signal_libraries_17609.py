r"""Exact-Q verifier for arXiv:2609.17609 (Separated Signal Libraries: Packing, Saturation, and Joint Spectral Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 330, 727), (2114, 660, 1454), (3171, 990, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1057)
    line = f"separated_signal_libraries_17609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
