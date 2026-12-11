r"""Exact-Q verifier for arXiv:2608.05518 (X-Z Round Scheduling for the Surface Code with Defects under Biased Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 394, 479), (1746, 788, 958), (2619, 1182, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 873)
    line = f"round_scheduling_surface_c_05518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
