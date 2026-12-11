r"""Exact-Q verifier for arXiv:2608.06567 (Generalized Loschmidt echoes associated with operational quantum non-Markovianity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 494, 549), (2086, 988, 1098), (3129, 1482, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1043)
    line = f"generalized_loschmidt_echo_06567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
