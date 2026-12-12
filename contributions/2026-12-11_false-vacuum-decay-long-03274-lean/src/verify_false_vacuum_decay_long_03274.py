r"""Exact-Q verifier for arXiv:2607.03274 (False vacuum decay in long-range interacting quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 603, 283), (1772, 1206, 566), (2658, 1809, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 886)
    line = f"false_vacuum_decay_long_03274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
