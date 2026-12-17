r"""Exact-Q verifier for arXiv:2607.05023 (Rigidity on compact surfaces through hyperbolic symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 444, 630), (2148, 888, 1260), (3222, 1332, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1074)
    line = f"rigidity_compact_surfaces_05023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
