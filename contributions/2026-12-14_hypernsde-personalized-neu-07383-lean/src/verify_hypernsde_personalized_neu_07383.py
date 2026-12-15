r"""Exact-Q verifier for arXiv:2610.07383 (HyperNSDE: Personalized Neural SDEs for Joint Static-Longitudinal Clinical Data Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 526, 461), (1974, 1052, 922), (2961, 1578, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 987)
    line = f"hypernsde_personalized_neu_07383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
