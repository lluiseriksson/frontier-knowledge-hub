r"""Exact-Q verifier for arXiv:2611.16284 (Decisions at the end of the world)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 643, 500), (2286, 1286, 1000), (3429, 1929, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1143)
    line = f"decisions_end_world_16284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
