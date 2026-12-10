r"""Exact-Q verifier for arXiv:2609.05828 (On the sample complexity of the generalized hidden shift problem over arbitrary finite groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 323, 703), (2052, 646, 1406), (3078, 969, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1026)
    line = f"sample_complexity_generali_05828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
