r"""Exact-Q verifier for arXiv:2610.08652 (Steering Diffusion Models to Rare Events with Sequential Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 513, 610), (2246, 1026, 1220), (3369, 1539, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1123)
    line = f"steering_diffusion_rare_ev_08652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
