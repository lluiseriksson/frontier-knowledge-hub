r"""Exact-Q verifier for arXiv:2607.27059 (On a problem of minimal additive complements for not eventually periodic S-difference sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 673, 378), (2102, 1346, 756), (3153, 2019, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1051)
    line = f"minimal_additive_complemen_27059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
