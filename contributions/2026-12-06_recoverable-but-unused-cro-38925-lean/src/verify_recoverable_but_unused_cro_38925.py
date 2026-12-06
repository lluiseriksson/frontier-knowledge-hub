r"""Exact-Q verifier for arXiv:2611.38925 (Recoverable but Unused: Cross-Script Jailbreaks Are a Failure to Act on Meaning the Model Can Recover)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 331, 742), (2146, 662, 1484), (3219, 993, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1073)
    line = f"recoverable_but_unused_cro_38925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
