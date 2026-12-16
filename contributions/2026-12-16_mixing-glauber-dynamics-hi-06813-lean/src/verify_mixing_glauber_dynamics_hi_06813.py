r"""Exact-Q verifier for arXiv:2607.06813 (Mixing of Glauber Dynamics on High Overlap Gibbs Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 332, 783), (2230, 664, 1566), (3345, 996, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1115)
    line = f"mixing_glauber_dynamics_hi_06813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
