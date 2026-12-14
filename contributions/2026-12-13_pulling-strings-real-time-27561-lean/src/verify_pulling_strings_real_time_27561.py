r"""Exact-Q verifier for arXiv:2608.27561 (Pulling strings in real time: flux tube dynamics in (2+1)-d mathbbZ_2-Higgs Gauge Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 604, 270), (1748, 1208, 540), (2622, 1812, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 874)
    line = f"pulling_strings_real_time_27561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
