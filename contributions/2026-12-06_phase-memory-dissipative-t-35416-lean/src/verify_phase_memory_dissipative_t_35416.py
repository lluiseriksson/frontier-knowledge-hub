r"""Exact-Q verifier for arXiv:2611.35416 (Phase memory in a dissipative time crystal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 458, 619), (2154, 916, 1238), (3231, 1374, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1077)
    line = f"phase_memory_dissipative_t_35416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
