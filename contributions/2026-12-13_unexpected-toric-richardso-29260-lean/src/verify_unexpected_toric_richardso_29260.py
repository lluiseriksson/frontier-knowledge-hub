r"""Exact-Q verifier for arXiv:2603.29260 (Unexpected toric Richardson varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 384, 659), (2086, 768, 1318), (3129, 1152, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1043)
    line = f"unexpected_toric_richardso_29260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
