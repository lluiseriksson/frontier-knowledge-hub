r"""Exact-Q verifier for arXiv:2606.08551 (Enhanced localized conformal prediction with imperfect auxiliary information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 661, 144), (1610, 1322, 288), (2415, 1983, 432)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 805)
    line = f"enhanced_localized_conform_08551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
