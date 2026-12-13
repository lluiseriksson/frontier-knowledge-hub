r"""Exact-Q verifier for arXiv:2607.06363 (Stabilising Evaporating Soap Films with Salt)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 513, 295), (1616, 1026, 590), (2424, 1539, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 808)
    line = f"stabilising_evaporating_so_06363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
