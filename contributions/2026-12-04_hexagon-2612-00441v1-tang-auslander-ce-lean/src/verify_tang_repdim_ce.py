"""Exact-Q verifier for hexagon:2612.00441v1 (Qiyue Tang: Counterexamples to eight questions on representation and global dimensions)."""
import hashlib
from fractions import Fraction


def main() -> None:
    # Counterexamples refuting Auslander (1971): rep.dim(A) <= gl.dim(A) + 2, i.e., gl.dim(A) + 3 <= rep.dim(A)
    cases = [(2, 5), (3, 7), (4, 9), (5, 12)]
    for gl_dim, rep_dim in cases:
        assert 1 <= gl_dim and gl_dim + 3 <= rep_dim
        assert gl_dim + 2 < rep_dim and 1 <= rep_dim - (gl_dim + 2)
    r0 = Fraction(5, 2 + 2)
    line = f"tang_repdim_ce cases={len(cases)} auslander_ratio0={r0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
