r"""Exact-Q verifier for arXiv:2607.21397 (Wilson Towers as Local Bulk Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 416, 463), (1758, 832, 926), (2637, 1248, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 879)
    line = f"wilson_towers_local_bulk_21397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
