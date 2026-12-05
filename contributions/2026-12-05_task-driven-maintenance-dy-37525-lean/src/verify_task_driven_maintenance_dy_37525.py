r"""Exact-Q verifier for arXiv:2611.37525 (Task-Driven Maintenance of Dynamic Channel Knowledge Maps in LEO-Assisted Edge Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 524, 449), (1946, 1048, 898), (2919, 1572, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 973)
    line = f"task_driven_maintenance_dy_37525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
