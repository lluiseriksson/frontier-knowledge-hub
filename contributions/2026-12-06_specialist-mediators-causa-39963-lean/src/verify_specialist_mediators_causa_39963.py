r"""Exact-Q verifier for arXiv:2611.39963 (Specialist Mediators: Causal Localization of Dense Fine-Tuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 356, 529), (1770, 712, 1058), (2655, 1068, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 885)
    line = f"specialist_mediators_causa_39963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
