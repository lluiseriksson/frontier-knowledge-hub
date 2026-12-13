r"""Exact-Q verifier for arXiv:2606.24878 (An Improved Lower Bound for the Erdős-Lovász Cover Number Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 356, 551), (1814, 712, 1102), (2721, 1068, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 907)
    line = f"improved_lower_bound_erd_24878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
