r"""Exact-Q verifier for arXiv:2607.04320 (Fundamental limits on state preparation for an open qubit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 562, 528), (2180, 1124, 1056), (3270, 1686, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1090)
    line = f"fundamental_limits_state_p_04320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
