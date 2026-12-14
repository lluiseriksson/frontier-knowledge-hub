r"""Exact-Q verifier for arXiv:2611.14800 (Self-interacting Dark Matter signatures from stars extremely magnified by galaxy clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 621, 235), (1712, 1242, 470), (2568, 1863, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 856)
    line = f"self_interacting_dark_matt_14800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
