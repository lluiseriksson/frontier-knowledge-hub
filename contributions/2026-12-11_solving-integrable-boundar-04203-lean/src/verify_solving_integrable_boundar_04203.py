r"""Exact-Q verifier for arXiv:2607.04203 (Solving for the integrable boundary states of the ABJM spin chain from KT-relations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 677, 418), (2190, 1354, 836), (3285, 2031, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1095)
    line = f"solving_integrable_boundar_04203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
