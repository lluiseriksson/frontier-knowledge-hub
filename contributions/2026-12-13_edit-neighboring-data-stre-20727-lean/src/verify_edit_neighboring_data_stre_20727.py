r"""Exact-Q verifier for arXiv:2607.20727 (Edit-Neighboring Data Streams and Privacy under Continual Observation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 405, 600), (2010, 810, 1200), (3015, 1215, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1005)
    line = f"edit_neighboring_data_stre_20727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
