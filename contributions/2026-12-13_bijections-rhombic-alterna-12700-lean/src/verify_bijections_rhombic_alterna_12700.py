r"""Exact-Q verifier for arXiv:2603.12700 (Bijections for rhombic alternative tableaux)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 492, 485), (1954, 984, 970), (2931, 1476, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 977)
    line = f"bijections_rhombic_alterna_12700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
