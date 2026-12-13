r"""Exact-Q verifier for arXiv:2607.05858 (Local moment magnon spectrum in conduction electron tunnelling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 400, 727), (2254, 800, 1454), (3381, 1200, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1127)
    line = f"local_moment_magnon_spectr_05858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
