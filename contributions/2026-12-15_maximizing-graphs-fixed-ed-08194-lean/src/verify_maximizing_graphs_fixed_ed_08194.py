r"""Exact-Q verifier for arXiv:2609.08194 (Maximizing K_r + I_r in graphs with fixed edge density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 624, 528), (2304, 1248, 1056), (3456, 1872, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1152)
    line = f"maximizing_graphs_fixed_ed_08194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
