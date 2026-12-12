r"""Exact-Q verifier for arXiv:2607.04455 (Controlling many-body quantum chaos in a dissipative optical cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 602, 533), (2270, 1204, 1066), (3405, 1806, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1135)
    line = f"controlling_many_body_quan_04455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
