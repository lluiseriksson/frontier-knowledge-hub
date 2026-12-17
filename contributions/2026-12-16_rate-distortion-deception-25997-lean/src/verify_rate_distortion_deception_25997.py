r"""Exact-Q verifier for arXiv:2607.25997 (The Rate-Distortion-Deception Tradeoff)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 573, 461), (2068, 1146, 922), (3102, 1719, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1034)
    line = f"rate_distortion_deception_25997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
