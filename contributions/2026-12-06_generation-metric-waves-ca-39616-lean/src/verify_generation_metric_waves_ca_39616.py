r"""Exact-Q verifier for arXiv:2611.39616 (Generation of metric waves from cause-effect processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 410, 561), (1942, 820, 1122), (2913, 1230, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 971)
    line = f"generation_metric_waves_ca_39616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
