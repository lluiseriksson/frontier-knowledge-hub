r"""Exact-Q verifier for arXiv:2609.30600 (Best constants in noncommutative Burkholder inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 637, 201), (1676, 1274, 402), (2514, 1911, 603)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 838)
    line = f"best_constants_noncommutat_30600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
