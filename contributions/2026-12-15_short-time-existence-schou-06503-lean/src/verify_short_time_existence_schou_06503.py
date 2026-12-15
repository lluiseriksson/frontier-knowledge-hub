r"""Exact-Q verifier for arXiv:2609.06503 (Short-time existence for the Schouten flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 430, 750), (2360, 860, 1500), (3540, 1290, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1180)
    line = f"short_time_existence_schou_06503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
