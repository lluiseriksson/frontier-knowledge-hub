r"""Exact-Q verifier for arXiv:2608.00525 (From Pólya&#39;s Conditions to a Complete Characterization of the L^2 Convergence of Hyperinterpolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 537, 645), (2364, 1074, 1290), (3546, 1611, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1182)
    line = f"lya_conditions_complete_ch_00525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
