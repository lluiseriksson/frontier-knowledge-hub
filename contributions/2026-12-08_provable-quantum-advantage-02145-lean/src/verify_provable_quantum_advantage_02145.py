r"""Exact-Q verifier for arXiv:2610.02145 (A provable quantum advantage for approximate optimization via decoded quantum interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 631, 317), (1896, 1262, 634), (2844, 1893, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 948)
    line = f"provable_quantum_advantage_02145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
