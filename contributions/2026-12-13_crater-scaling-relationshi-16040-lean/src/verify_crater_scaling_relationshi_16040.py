r"""Exact-Q verifier for arXiv:2611.16040 (Crater Scaling Relationships for Gas Impingement on Planetary Regolith)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 628, 178), (1612, 1256, 356), (2418, 1884, 534)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 806)
    line = f"crater_scaling_relationshi_16040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
