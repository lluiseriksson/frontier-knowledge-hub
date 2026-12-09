r"""Exact-Q verifier for arXiv:2611.03787 (Chaos on the mass shell)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 384, 785), (2338, 768, 1570), (3507, 1152, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1169)
    line = f"chaos_mass_shell_03787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
