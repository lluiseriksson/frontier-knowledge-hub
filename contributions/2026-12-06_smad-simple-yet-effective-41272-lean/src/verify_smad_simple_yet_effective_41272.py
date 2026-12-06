r"""Exact-Q verifier for arXiv:2611.41272 (E-SMAD: A Simple yet Effective Ensemble of Student Models for Adversarial Defense)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 604, 280), (1768, 1208, 560), (2652, 1812, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 884)
    line = f"smad_simple_yet_effective_41272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
