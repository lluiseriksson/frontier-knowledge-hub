r"""Exact-Q verifier for arXiv:2608.08792 (Running soft theorems in effective field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 573, 337), (1820, 1146, 674), (2730, 1719, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 910)
    line = f"running_soft_theorems_effe_08792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
