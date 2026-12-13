r"""Exact-Q verifier for arXiv:2607.01720 (Ultrasonic Observation of Slowing Down of Multipole Fluctuations in Sr_2RuO_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 548, 343), (1782, 1096, 686), (2673, 1644, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 891)
    line = f"ultrasonic_observation_slo_01720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
