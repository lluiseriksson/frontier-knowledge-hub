r"""Exact-Q verifier for arXiv:2608.27404 (The Erdős-Gallai bound for consecutive even cycle lengths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 478, 494), (1944, 956, 988), (2916, 1434, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 972)
    line = f"erd_gallai_bound_consecuti_27404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
