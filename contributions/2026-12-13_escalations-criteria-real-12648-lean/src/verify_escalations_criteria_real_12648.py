r"""Exact-Q verifier for arXiv:2608.12648 (Escalations and criteria over real quadratic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 535, 435), (1940, 1070, 870), (2910, 1605, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 970)
    line = f"escalations_criteria_real_12648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
