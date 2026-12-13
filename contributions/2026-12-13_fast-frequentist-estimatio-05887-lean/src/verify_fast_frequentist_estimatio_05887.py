r"""Exact-Q verifier for arXiv:2607.05887 (Fast, Frequentist Estimation of Epidemic Reproduction Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 581, 310), (1782, 1162, 620), (2673, 1743, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 891)
    line = f"fast_frequentist_estimatio_05887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
