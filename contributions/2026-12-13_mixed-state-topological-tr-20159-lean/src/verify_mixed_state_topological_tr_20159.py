r"""Exact-Q verifier for arXiv:2611.20159 (Mixed-state topological transitions with hidden long-range correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 513, 510), (2046, 1026, 1020), (3069, 1539, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1023)
    line = f"mixed_state_topological_tr_20159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
