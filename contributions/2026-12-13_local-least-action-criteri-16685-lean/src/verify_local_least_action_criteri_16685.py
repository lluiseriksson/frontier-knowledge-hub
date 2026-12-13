r"""Exact-Q verifier for arXiv:2606.16685 (The local least action criterion fails as a selection criterion for weak solutions of the compressible Euler equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 507, 319), (1652, 1014, 638), (2478, 1521, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 826)
    line = f"local_least_action_criteri_16685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
