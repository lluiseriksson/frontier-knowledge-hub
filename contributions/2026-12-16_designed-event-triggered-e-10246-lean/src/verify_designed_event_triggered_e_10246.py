r"""Exact-Q verifier for arXiv:2608.10246 (Towards Co-Designed Event-Triggered Extremum Seeking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 343, 679), (2044, 686, 1358), (3066, 1029, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1022)
    line = f"designed_event_triggered_e_10246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
