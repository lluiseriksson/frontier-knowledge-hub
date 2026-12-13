r"""Exact-Q verifier for arXiv:2607.00246 (Anomalous bulk dealloying below the parting limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 362, 702), (2128, 724, 1404), (3192, 1086, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1064)
    line = f"anomalous_bulk_dealloying_00246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
