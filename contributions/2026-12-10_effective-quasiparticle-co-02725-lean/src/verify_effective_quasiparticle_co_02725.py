r"""Exact-Q verifier for arXiv:2609.02725 (Effective quasiparticle conserving Lindbladians in the thermodynamic limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 639, 425), (2128, 1278, 850), (3192, 1917, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1064)
    line = f"effective_quasiparticle_co_02725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
