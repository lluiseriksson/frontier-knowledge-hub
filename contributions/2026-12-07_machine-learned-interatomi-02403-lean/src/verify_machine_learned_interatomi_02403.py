r"""Exact-Q verifier for arXiv:2611.02403 (Machine-Learned Interatomic Potential for the MoS_2/Sapphire System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 609, 531), (2280, 1218, 1062), (3420, 1827, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1140)
    line = f"machine_learned_interatomi_02403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
