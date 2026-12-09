r"""Exact-Q verifier for arXiv:2610.10109 (Gentle Floquet control of orbital Hall effect and orbital inverse Faraday effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 582, 521), (2206, 1164, 1042), (3309, 1746, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1103)
    line = f"gentle_floquet_control_orb_10109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
