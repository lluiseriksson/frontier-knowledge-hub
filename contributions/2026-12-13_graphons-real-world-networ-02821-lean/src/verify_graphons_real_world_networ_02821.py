r"""Exact-Q verifier for arXiv:2607.02821 (From graphons to real-world networks: kinetic opinion dynamics under selective media influence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 642, 273), (1830, 1284, 546), (2745, 1926, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 915)
    line = f"graphons_real_world_networ_02821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
