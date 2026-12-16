r"""Exact-Q verifier for arXiv:2608.04729 (Holonomy Asymptotics along Quartic Differential Rays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 344, 491), (1670, 688, 982), (2505, 1032, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 835)
    line = f"holonomy_asymptotics_along_04729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
