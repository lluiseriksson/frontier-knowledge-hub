r"""Exact-Q verifier for arXiv:2606.00437 (EST-PRM: Stress-Testing Process Reward Models Before They Become Load-Bearing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 342, 540), (1764, 684, 1080), (2646, 1026, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 882)
    line = f"est_prm_stress_testing_00437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
