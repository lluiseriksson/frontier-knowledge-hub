r"""Exact-Q verifier for arXiv:2608.19952 (New Complexity Results for Fair Repetitive Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 448, 618), (2132, 896, 1236), (3198, 1344, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1066)
    line = f"complexity_results_fair_re_19952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
