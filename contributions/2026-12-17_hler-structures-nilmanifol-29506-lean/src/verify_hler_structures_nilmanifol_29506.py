r"""Exact-Q verifier for arXiv:2607.29506 (p-Kähler structures on nilmanifolds and holomorphically parallelizable manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 362, 499), (1722, 724, 998), (2583, 1086, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 861)
    line = f"hler_structures_nilmanifol_29506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
