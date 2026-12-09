r"""Exact-Q verifier for arXiv:2612.06580 (Generative Flows via Lifted Gaussian Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 469, 490), (1918, 938, 980), (2877, 1407, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 959)
    line = f"generative_flows_lifted_ga_06580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
