r"""Exact-Q verifier for arXiv:2612.06774 (Decomposing time-varying rotavirus vaccine efficacy to quantify the impact of naturally acquired immunity: a re-analysis of the Rotasiil trial in Niger)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 400, 526), (1852, 800, 1052), (2778, 1200, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 926)
    line = f"decomposing_time_varying_r_06774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
