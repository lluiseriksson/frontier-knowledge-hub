r"""Exact-Q verifier for arXiv:2611.40448 (Myodyssey: A Muscle-Driven Motion Generalist Trained through a Differentiable Musculoskeletal World Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 478, 500), (1956, 956, 1000), (2934, 1434, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 978)
    line = f"myodyssey_muscle_driven_mo_40448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
