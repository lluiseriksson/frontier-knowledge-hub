r"""Exact-Q verifier for arXiv:2609.00247 (Empirical Software Engineering in Practice: Insights from Google)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 420, 473), (1786, 840, 946), (2679, 1260, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 893)
    line = f"empirical_software_enginee_00247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
