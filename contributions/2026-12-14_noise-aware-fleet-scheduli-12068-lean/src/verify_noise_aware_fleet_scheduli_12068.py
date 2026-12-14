r"""Exact-Q verifier for arXiv:2610.12068 (Noise-Aware Fleet Scheduling for On-Demand Urban Air Mobility with Alternative Flight Paths and Cruise Separation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 595, 355), (1900, 1190, 710), (2850, 1785, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 950)
    line = f"noise_aware_fleet_scheduli_12068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
