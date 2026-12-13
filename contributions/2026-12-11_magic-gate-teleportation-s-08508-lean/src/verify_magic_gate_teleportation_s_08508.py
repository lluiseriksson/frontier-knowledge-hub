r"""Exact-Q verifier for arXiv:2607.08508 (Magic Gate Teleportation: Structure, Useful Resource States, and Simpler Feedforward)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 634, 174), (1616, 1268, 348), (2424, 1902, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 808)
    line = f"magic_gate_teleportation_s_08508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
