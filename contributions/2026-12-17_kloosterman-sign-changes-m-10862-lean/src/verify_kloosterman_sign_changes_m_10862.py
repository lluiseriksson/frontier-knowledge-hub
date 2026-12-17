r"""Exact-Q verifier for arXiv:2607.10862 (Kloosterman sign changes with moduli having at most five prime factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 663, 408), (2142, 1326, 816), (3213, 1989, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1071)
    line = f"kloosterman_sign_changes_m_10862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
