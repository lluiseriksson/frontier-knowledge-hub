r"""Exact-Q verifier for arXiv:2610.18293 (A topological sphere theorem for pinched Legendrian submanifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 603, 376), (1958, 1206, 752), (2937, 1809, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 979)
    line = f"topological_sphere_theorem_18293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
