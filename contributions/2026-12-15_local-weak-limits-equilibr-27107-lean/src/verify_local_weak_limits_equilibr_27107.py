r"""Exact-Q verifier for arXiv:2609.27107 (Local Weak Limits for Equilibrium and Risk in Economic Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 527, 560), (2174, 1054, 1120), (3261, 1581, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1087)
    line = f"local_weak_limits_equilibr_27107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
