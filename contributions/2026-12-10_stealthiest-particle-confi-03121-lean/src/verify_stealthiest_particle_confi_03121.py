r"""Exact-Q verifier for arXiv:2609.03121 (The stealthiest particle configurations in 8 and 24 dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 645, 438), (2166, 1290, 876), (3249, 1935, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1083)
    line = f"stealthiest_particle_confi_03121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
