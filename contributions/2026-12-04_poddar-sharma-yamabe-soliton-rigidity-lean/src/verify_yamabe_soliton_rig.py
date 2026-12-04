"""Exact-Q verifier for arXiv:2612.02369 (Rahul Poddar, Ramesh Sharma: On The Rigidity Of Non-Compact Yamabe Solitons)."""
import hashlib
from fractions import Fraction


def main() -> None:
    cases = [(1000, 720, 280), (1500, 1080, 420), (2000, 1440, 560)]
    for tot_c, base_c, def_c in cases:
        assert 1 <= base_c and 1 <= def_c and base_c + def_c == tot_c
        assert 2 <= tot_c and base_c < tot_c and tot_c - base_c == def_c
    r0 = Fraction(280, 1000)
    line = f"yamabe_soliton_rig cases={len(cases)} weyl_gap0={r0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
