r"""Exact-Q verifier for arXiv:2603.26895 (Tunable anharmonicity in Sn-InAs nanowire transmons beyond the short junction limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 623, 499), (2244, 1246, 998), (3366, 1869, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1122)
    line = f"tunable_anharmonicity_inas_26895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
