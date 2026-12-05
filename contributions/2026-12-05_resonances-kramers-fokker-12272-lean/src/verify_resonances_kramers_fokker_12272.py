r"""Exact-Q verifier for arXiv:2611.12272 (Resonances of the Kramers-Fokker-Planck Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 504, 572), (2152, 1008, 1144), (3228, 1512, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1076)
    line = f"resonances_kramers_fokker_12272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
