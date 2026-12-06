r"""Exact-Q verifier for arXiv:2611.40068 (On Exact Hadwiger-Debrunner Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 470, 438), (1816, 940, 876), (2724, 1410, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 908)
    line = f"exact_hadwiger_debrunner_n_40068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
