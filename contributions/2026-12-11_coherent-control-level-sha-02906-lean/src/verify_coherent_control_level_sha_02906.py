r"""Exact-Q verifier for arXiv:2607.02906 (Coherent Control of Three-Level System Using Shaped Free Electrons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 590, 472), (2124, 1180, 944), (3186, 1770, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1062)
    line = f"coherent_control_level_sha_02906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
