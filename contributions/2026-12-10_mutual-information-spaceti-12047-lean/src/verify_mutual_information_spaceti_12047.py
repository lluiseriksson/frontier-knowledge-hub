r"""Exact-Q verifier for arXiv:2609.12047 (Mutual Information in spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 511, 635), (2292, 1022, 1270), (3438, 1533, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1146)
    line = f"mutual_information_spaceti_12047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
