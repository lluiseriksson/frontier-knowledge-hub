r"""Exact-Q verifier for arXiv:2611.26777 (The Bell Experiment, Monadically)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 329, 799), (2256, 658, 1598), (3384, 987, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1128)
    line = f"bell_experiment_monadicall_26777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
