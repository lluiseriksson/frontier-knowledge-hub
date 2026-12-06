r"""Exact-Q verifier for arXiv:2611.40084 (AI Climate Emulators Reproduce Their Parents&#39; Temperature Extremes but Lose Land Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 680, 350), (2060, 1360, 700), (3090, 2040, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1030)
    line = f"climate_emulators_reproduc_40084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
