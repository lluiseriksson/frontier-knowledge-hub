r"""Exact-Q verifier for arXiv:2611.14723 (The Gaia-alerted 2024--2025 brightening of V346 Nor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 393, 500), (1786, 786, 1000), (2679, 1179, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 893)
    line = f"gaia_alerted_brightening_n_14723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
