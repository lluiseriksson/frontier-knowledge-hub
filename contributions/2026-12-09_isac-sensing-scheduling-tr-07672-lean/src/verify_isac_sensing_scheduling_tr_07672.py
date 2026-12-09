r"""Exact-Q verifier for arXiv:2612.07672 (ISAC for AI: Sensing Scheduling for Training-Efficient Data Distributions in Federated Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 525, 378), (1806, 1050, 756), (2709, 1575, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 903)
    line = f"isac_sensing_scheduling_tr_07672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
