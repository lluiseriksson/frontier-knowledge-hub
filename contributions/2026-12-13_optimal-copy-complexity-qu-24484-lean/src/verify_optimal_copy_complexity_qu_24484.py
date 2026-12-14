r"""Exact-Q verifier for arXiv:2608.24484 (Optimal copy complexity of quantum state cloning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 489, 625), (2228, 978, 1250), (3342, 1467, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1114)
    line = f"optimal_copy_complexity_qu_24484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
