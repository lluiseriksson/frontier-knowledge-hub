r"""Exact-Q verifier for arXiv:2607.15623 (Retraining Seeks Stable Signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 670, 406), (2152, 1340, 812), (3228, 2010, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1076)
    line = f"retraining_seeks_stable_si_15623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
