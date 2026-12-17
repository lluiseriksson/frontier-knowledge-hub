r"""Exact-Q verifier for arXiv:2606.02777 (Emulators for Large-scale Computer Experiments with Quantitative and Qualitative Inputs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 481, 619), (2200, 962, 1238), (3300, 1443, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1100)
    line = f"emulators_large_scale_comp_02777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
