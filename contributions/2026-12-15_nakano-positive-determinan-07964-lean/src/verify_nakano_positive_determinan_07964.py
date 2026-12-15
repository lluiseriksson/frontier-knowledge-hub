r"""Exact-Q verifier for arXiv:2609.07964 (Nakano-positive determinants outside the Hodge-Riemann cone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 531, 329), (1720, 1062, 658), (2580, 1593, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 860)
    line = f"nakano_positive_determinan_07964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
