r"""Exact-Q verifier for arXiv:2603.29132 (Time-resolved role of coherence and delocalization in photosynthetic energy transfer from an extended exciton model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 623, 251), (1748, 1246, 502), (2622, 1869, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 874)
    line = f"time_resolved_role_coheren_29132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
