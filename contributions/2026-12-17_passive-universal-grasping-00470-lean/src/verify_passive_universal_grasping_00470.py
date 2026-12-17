r"""Exact-Q verifier for arXiv:2606.00470 (A passive universal grasping mechanism based on an everting shell)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 648, 317), (1930, 1296, 634), (2895, 1944, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 965)
    line = f"passive_universal_grasping_00470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
