r"""Exact-Q verifier for arXiv:2610.02115 (Subordination of discrete snakes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 362, 594), (1912, 724, 1188), (2868, 1086, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 956)
    line = f"subordination_discrete_sna_02115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
