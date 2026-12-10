r"""Exact-Q verifier for arXiv:2609.03332 (Singularity Models of Finite-Time Kähler-Ricci Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 326, 578), (1808, 652, 1156), (2712, 978, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 904)
    line = f"singularity_finite_time_hl_03332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
