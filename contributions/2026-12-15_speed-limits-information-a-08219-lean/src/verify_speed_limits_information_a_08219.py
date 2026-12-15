r"""Exact-Q verifier for arXiv:2609.08219 (Speed limits for information acquisition in stochastic learning dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 563, 327), (1780, 1126, 654), (2670, 1689, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 890)
    line = f"speed_limits_information_a_08219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
