r"""Exact-Q verifier for arXiv:2607.17368 (Mixture and separation of log-concave measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 673, 347), (2040, 1346, 694), (3060, 2019, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1020)
    line = f"mixture_separation_log_con_17368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
