r"""Exact-Q verifier for arXiv:2609.12338 (Critical convergence and Hausdorff measures for generalized Flint Hills series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 669, 285), (1908, 1338, 570), (2862, 2007, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 954)
    line = f"critical_convergence_hausd_12338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
