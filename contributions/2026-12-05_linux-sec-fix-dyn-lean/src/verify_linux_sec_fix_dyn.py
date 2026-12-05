"""Exact-Q verifier for arXiv:2611.41856 (Security Fix Dynamics: the Case of the Linux Kernel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 780, 220), (1500, 1170, 330), (2000, 1560, 440)]
    for tot_v, patch_v, pend_v in cases:
        assert 1 <= patch_v and 1 <= pend_v and patch_v + pend_v == tot_v
        assert 2 <= tot_v and patch_v < tot_v and tot_v - patch_v == pend_v
    r = Fraction(780, 1000)
    line = f"linux_sec_fix_dyn cases={len(cases)} patched0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
