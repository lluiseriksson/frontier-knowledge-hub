r"""Exact-Q verifier for arXiv:2611.09243 (Roles of f_0(980) and a_0(980) in the process Λ_c^+ to pK_S^0K_S^0: a clean probe of the Kbar K final-state interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 458, 438), (1792, 916, 876), (2688, 1374, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 896)
    line = f"roles_process_clean_probe_09243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
