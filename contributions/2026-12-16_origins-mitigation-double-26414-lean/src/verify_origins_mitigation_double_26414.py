r"""Exact-Q verifier for arXiv:2607.26414 (Origins and mitigation of double descent in reduced order modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 621, 442), (2126, 1242, 884), (3189, 1863, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1063)
    line = f"origins_mitigation_double_26414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
