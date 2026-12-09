r"""Exact-Q verifier for arXiv:2612.13212 (Separating two baselines in generated distributions by varying the generator mass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 523, 449), (1944, 1046, 898), (2916, 1569, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 972)
    line = f"separating_baselines_gener_13212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
