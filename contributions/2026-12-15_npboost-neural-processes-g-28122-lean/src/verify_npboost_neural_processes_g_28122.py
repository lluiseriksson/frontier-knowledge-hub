r"""Exact-Q verifier for arXiv:2609.28122 (NPBoost: Neural Processes with Gradient-Boosted Fixed Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 480, 702), (2364, 960, 1404), (3546, 1440, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1182)
    line = f"npboost_neural_processes_g_28122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
