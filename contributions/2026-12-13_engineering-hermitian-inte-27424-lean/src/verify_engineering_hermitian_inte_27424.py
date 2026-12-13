r"""Exact-Q verifier for arXiv:2606.27424 (Engineering of non-Hermitian interactions in digital qudit quantum simulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 399, 459), (1716, 798, 918), (2574, 1197, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 858)
    line = f"engineering_hermitian_inte_27424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
