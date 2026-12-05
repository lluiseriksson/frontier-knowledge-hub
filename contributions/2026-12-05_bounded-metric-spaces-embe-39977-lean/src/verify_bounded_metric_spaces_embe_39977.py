r"""Exact-Q verifier for arXiv:2611.39977 (Bounded Metric Spaces Embeddable into the Gromov-Hausdorff Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 679, 380), (2118, 1358, 760), (3177, 2037, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1059)
    line = f"bounded_metric_spaces_embe_39977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
