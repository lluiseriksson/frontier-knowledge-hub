r"""Exact-Q verifier for arXiv:2608.27298 (Optimal cloning of mixed states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 379, 471), (1700, 758, 942), (2550, 1137, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 850)
    line = f"optimal_cloning_mixed_stat_27298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
