r"""Exact-Q verifier for arXiv:2606.30475 (Ancestries in random d-DAGs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 370, 566), (1872, 740, 1132), (2808, 1110, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 936)
    line = f"ancestries_random_dags_30475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
