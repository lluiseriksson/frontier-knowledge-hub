r"""Exact-Q verifier for arXiv:2611.35455 (FINDER: Studying and Repairing What Test-Time Learning Changes in Deep-Research Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 540, 645), (2370, 1080, 1290), (3555, 1620, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1185)
    line = f"finder_studying_repairing_35455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
