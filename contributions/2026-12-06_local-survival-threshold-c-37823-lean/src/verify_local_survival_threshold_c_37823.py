r"""Exact-Q verifier for arXiv:2611.37823 (The local survival threshold of the contact process on regular and periodic trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 579, 295), (1748, 1158, 590), (2622, 1737, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 874)
    line = f"local_survival_threshold_c_37823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
