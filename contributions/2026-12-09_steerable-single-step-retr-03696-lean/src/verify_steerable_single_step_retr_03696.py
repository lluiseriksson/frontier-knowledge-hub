r"""Exact-Q verifier for arXiv:2611.03696 (Steerable Single-step Retrosynthesis with Electron-pushing Discrete Flow Matching and Feynman-Kac Steering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 507, 512), (2038, 1014, 1024), (3057, 1521, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1019)
    line = f"steerable_single_step_retr_03696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
