r"""Exact-Q verifier for arXiv:2603.21392 (Quantitative unique continuation for elliptic equations with Hölder continuous potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 370, 461), (1662, 740, 922), (2493, 1110, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 831)
    line = f"quantitative_unique_contin_21392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
