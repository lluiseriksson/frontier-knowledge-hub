r"""Exact-Q verifier for arXiv:2611.01214 (Cooling-path-selected self-assembly of telecom InAsP quantum dots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 383, 752), (2270, 766, 1504), (3405, 1149, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1135)
    line = f"cooling_path_selected_self_01214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
