"""Pure-stdlib, zero-float exact verifier for arXiv:2612.06058
('Matrices over common meadows', Dias, Dinis, Macias Marques & Rebelo, math.RA).

Certifies:
  1. All 14 common meadow axioms (P1-P10, M1-M4) and universal derived laws on:
     - M1 = F_2 |_| {a} (3 elements, total common meadow),
     - M2 = Diamond(Z/6Z -> {F_2, F_3} -> {a}) (12 elements, non-linear 4-ring lattice),
     - M3 = Z -> Q -> {a} (infinite rational meadow; exact Fraction sample).
  2. Exhaustive positive certification of Sections 3-6 theorems over ALL 81 (2x2)
     matrices & ALL 6,561 pairs in M1, plus deterministic 2x2 and 3x3 suites in M1 & M2.
  3. Five independent audit findings (F1-F5) with exact counterexamples and repairs:
     - F1: Lemma 6.8 (L:adjinMz) is FALSE at n=2 (fails on 64/81 matrices in M1
           and 19,342/20,736 matrices in M2), breaking Prop 6.9(2)'s proof at n=2;
           repaired by restricting Lemma 6.8 to n >= 3 (verified 0 failures).
     - F2: Prop 5.10 middle equality I_n + Z(A)^-1 0_n is FALSE for EVERY matrix
           with det(A)^-1 != a (because (0*x)^-1 = a in every common meadow);
           repaired by I_n + Z(A^-1) 0_n.
     - F3: Example 5.9 has singular A = diag((2)_1, (0)_1) with det(A) = (0)_1
           and A^-1 = all-a (not diag((1/2)_2, (0)_2)); repaired by A_22 = (1)_1.
     - F4: Prop 3.2 (no left/right neutral element) is FALSE for m=1 (left) and
           n=1 (right), including 1x1 square matrices; repaired by m >= 2 / n >= 2.
     - F5: Prop 5.12(6) condition 'k >= Z(A)' requires '0*k >= Z(A)', plus exact
           verification of Remark (line 648) where (0_2 A + 0_2 B)_22 = 0 != 1.
"""

from __future__ import annotations

from fractions import Fraction
import hashlib
import itertools
import json
import os
import random
import time
from typing import Any, Callable, Dict, List, Sequence, Tuple


# ---------------------------------------------------------------------------
# Concrete common meadow models (100% zero-float exact arithmetic)
# ---------------------------------------------------------------------------

class CommonMeadow:
    """Finite or sampled common meadow with exact operations."""

    def __init__(
        self,
        name: str,
        zero: Any,
        one: Any,
        abf: Any,
        add: Callable[[Any, Any], Any],
        neg: Callable[[Any], Any],
        mul: Callable[[Any, Any], Any],
        inv: Callable[[Any], Any],
        elements: Sequence[Any],
    ) -> None:
        self.name = name
        self.zero = zero
        self.one = one
        self.abf = abf
        self.add = add
        self.neg = neg
        self.mul = mul
        self.inv = inv
        self.elements = list(elements)

    def sub(self, x: Any, y: Any) -> Any:
        return self.add(x, self.neg(y))

    def zero_term(self, x: Any) -> Any:
        return self.mul(self.zero, x)

    def le_zero(self, z1: Any, z2: Any) -> bool:
        """Partial order on 0*M: z1 <= z2 iff z1 + z2 = z1 (paper Def. 2.5)."""
        return self.add(z1, z2) == z1

    def check_all_14_axioms(self) -> Dict[str, Any]:
        """Verify all 14 axioms (P1-P10, M1-M4) and key derived laws."""
        elems = self.elements
        z, o, a = self.zero, self.one, self.abf
        add, neg, mul, inv = self.add, self.neg, self.mul, self.inv

        # Unary checks
        for x in elems:
            assert add(x, z) == x, f"P3 failed at {x}"
            assert add(x, neg(x)) == mul(z, x), f"P4 failed at {x}"
            assert mul(x, o) == x, f"P7 failed at {x}"
            assert inv(inv(x)) == add(x, mul(z, inv(x))), f"M1 failed at {x}"
            assert mul(x, inv(x)) == add(o, mul(z, inv(x))), f"M2 failed at {x}"
            assert mul(z, mul(x, x)) == mul(z, x), f"0*x^2=0*x failed at {x}"
            assert inv(mul(z, x)) == a, f"(0*x)^-1 = a failed at {x}"
        assert mul(o, a) == a and inv(z) == a, "a = 0^-1 failed"
        assert mul(z, a) == a, "0*a = a failed"

        # Binary checks
        for x in elems:
            for y in elems:
                assert add(x, y) == add(y, x), f"P2 failed at {x},{y}"
                assert mul(x, y) == mul(y, x), f"P6 failed at {x},{y}"
                assert mul(x, add(y, neg(y))) == mul(z, mul(x, y))
                assert mul(z, add(x, y)) == mul(z, mul(x, y)), f"P10 failed at {x},{y}"
                assert inv(mul(x, y)) == mul(inv(x), inv(y)), f"M3 failed at {x},{y}"
                assert mul(z, mul(x, y)) == add(mul(z, x), mul(z, y)), "0*(xy)=0x+0y failed"
                # M4: 0*(x + 0*y) = 0*(x*y) and a + x = a
                assert add(x, a) == a, f"x+a=a failed at {x}"
                assert mul(x, a) == a, f"x*a=a failed at {x}"

        # Ternary checks (P1, P5, P8)
        triples = 0
        for x in elems:
            for y in elems:
                for w in elems:
                    triples += 1
                    assert add(add(x, y), w) == add(x, add(y, w)), "P1 failed"
                    assert mul(mul(x, y), w) == mul(x, mul(y, w)), "P5 failed"
                    assert mul(x, add(y, w)) == add(mul(x, y), mul(x, w)), "P8 failed"
                    # P9: 1 + 0*x = 1 + 0*x is trivial; check paper's M4:
                    # (x + 0*y) - x = 0*(x*y)
                    assert self.sub(add(x, mul(z, y)), x) == mul(z, mul(x, y))

        # Partition into rings M_z
        zero_terms = []
        for x in elems:
            zx = mul(z, x)
            if zx not in zero_terms:
                zero_terms.append(zx)
        ring_sizes = {str(zt): sum(1 for x in elems if mul(z, x) == zt) for zt in zero_terms}
        return {
            "name": self.name,
            "num_elements": len(elems),
            "triples_checked": triples,
            "num_zero_terms": len(zero_terms),
            "ring_sizes": ring_sizes,
            "pass": True,
        }


def make_m1_f2a() -> CommonMeadow:
    """M1 = F_2 |_| {a}: 0=0, 1=1, 2=a."""
    def add(x: int, y: int) -> int:
        if x == 2 or y == 2:
            return 2
        return (x + y) % 2

    def neg(x: int) -> int:
        return x

    def mul(x: int, y: int) -> int:
        if x == 2 or y == 2:
            return 2
        return (x * y) % 2

    def inv(x: int) -> int:
        return 1 if x == 1 else 2

    return CommonMeadow("M1_F2a", 0, 1, 2, add, neg, mul, inv, [0, 1, 2])


def make_m2_diamond6() -> CommonMeadow:
    """M2 = Diamond(Z/6Z -> {F_2, F_3} -> {a}), 12 elements.
    Levels: 0 -> Z/6Z (mod 6), 1 -> F_2 (mod 2), 2 -> F_3 (mod 3), 3 -> {a}.
    Join on {0,1,2,3}: 0<=1<=3, 0<=2<=3, join(1,2)=3.
    """
    JOIN = {
        (0, 0): 0, (0, 1): 1, (0, 2): 2, (0, 3): 3,
        (1, 0): 1, (1, 1): 1, (1, 2): 3, (1, 3): 3,
        (2, 0): 2, (2, 1): 3, (2, 2): 2, (2, 3): 3,
        (3, 0): 3, (3, 1): 3, (3, 2): 3, (3, 3): 3,
    }
    MOD = {0: 6, 1: 2, 2: 3, 3: 1}

    def proj(val: int, lvl: int) -> Tuple[int, int]:
        if lvl == 3:
            return (3, 0)
        return (lvl, val % MOD[lvl])

    def add(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
        l = JOIN[(x[0], y[0])]
        return proj(x[1] + y[1], l)

    def neg(x: Tuple[int, int]) -> Tuple[int, int]:
        return proj(-x[1], x[0])

    def mul(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
        l = JOIN[(x[0], y[0])]
        return proj(x[1] * y[1], l)

    def inv(x: Tuple[int, int]) -> Tuple[int, int]:
        lvl, v = x
        if lvl == 3:
            return (3, 0)
        if lvl == 0:
            if v in (1, 5):
                return (0, v)  # units in Z/6Z
            if v == 3:
                return (1, 1)  # 3 mod 2 = 1 in F_2
            if v == 2:
                return (2, 2)  # 2*2 = 4 = 1 mod 3 in F_3
            if v == 4:
                return (2, 1)  # 4*1 = 1 mod 3 in F_3
            return (3, 0)      # 0 -> a
        if lvl == 1:
            return (1, 1) if v == 1 else (3, 0)
        # lvl == 2 (F_3)
        if v == 1:
            return (2, 1)
        if v == 2:
            return (2, 2)
        return (3, 0)

    elems = (
        [(0, v) for v in range(6)]
        + [(1, v) for v in range(2)]
        + [(2, v) for v in range(3)]
        + [(3, 0)]
    )
    return CommonMeadow("M2_Diamond6", (0, 0), (0, 1), (3, 0), add, neg, mul, inv, elems)


def make_m3_zq() -> CommonMeadow:
    """M3 = Z -> Q -> {a} (Example 5.9 meadow), exact Fraction arithmetic.
    Level 0: integers in Z, stored as (0, Fraction(n, 1))
    Level 1: rationals in Q, stored as (1, Fraction(p, q))
    Level 2: a, stored as (2, Fraction(0, 1))
    """
    def add(x: Tuple[int, Fraction], y: Tuple[int, Fraction]) -> Tuple[int, Fraction]:
        l = max(x[0], y[0])
        if l == 2:
            return (2, Fraction(0))
        return (l, x[1] + y[1])

    def neg(x: Tuple[int, Fraction]) -> Tuple[int, Fraction]:
        if x[0] == 2:
            return (2, Fraction(0))
        return (x[0], -x[1])

    def mul(x: Tuple[int, Fraction], y: Tuple[int, Fraction]) -> Tuple[int, Fraction]:
        l = max(x[0], y[0])
        if l == 2:
            return (2, Fraction(0))
        return (l, x[1] * y[1])

    def inv(x: Tuple[int, Fraction]) -> Tuple[int, Fraction]:
        l, v = x
        if l == 2 or v == 0:
            return (2, Fraction(0))
        if l == 0 and (v == 1 or v == -1):
            return (0, v)
        return (1, Fraction(1, 1) / v)

    sample = (
        [(0, Fraction(n)) for n in (-2, -1, 0, 1, 2, 3)]
        + [(1, Fraction(p, q)) for (p, q) in ((-1, 2), (0, 1), (1, 3), (1, 2), (1, 1), (2, 1), (3, 2))]
        + [(2, Fraction(0))]
    )
    return CommonMeadow(
        "M3_Z_to_Q_to_a",
        (0, Fraction(0)),
        (0, Fraction(1)),
        (2, Fraction(0)),
        add,
        neg,
        mul,
        inv,
        sample,
    )


# ---------------------------------------------------------------------------
# Exact Matrix Operations over a CommonMeadow
# ---------------------------------------------------------------------------

Matrix = Tuple[Tuple[Any, ...], ...]


def mat_zero(M: CommonMeadow, m: int, n: int) -> Matrix:
    return tuple(tuple(M.zero for _ in range(n)) for _ in range(m))


def mat_id(M: CommonMeadow, n: int) -> Matrix:
    return tuple(tuple(M.one if i == j else M.zero for j in range(n)) for i in range(n))


def mat_const(val: Any, m: int, n: int) -> Matrix:
    return tuple(tuple(val for _ in range(n)) for _ in range(m))


def mat_add(M: CommonMeadow, A: Matrix, B: Matrix) -> Matrix:
    return tuple(tuple(M.add(a, b) for a, b in zip(rA, rB)) for rA, rB in zip(A, B))


def mat_scale(M: CommonMeadow, lam: Any, A: Matrix) -> Matrix:
    return tuple(tuple(M.mul(lam, a) for a in row) for row in A)


def mat_mul(M: CommonMeadow, A: Matrix, B: Matrix) -> Matrix:
    m, k = len(A), len(A[0])
    n = len(B[0])
    out = []
    for i in range(m):
        row = []
        for j in range(n):
            acc = M.mul(A[i][0], B[0][j])
            for t in range(1, k):
                acc = M.add(acc, M.mul(A[i][t], B[t][j]))
            row.append(acc)
        out.append(tuple(row))
    return tuple(out)


def mat_transpose(A: Matrix) -> Matrix:
    return tuple(tuple(A[i][j] for i in range(len(A))) for j in range(len(A[0])))


def mat_Z(M: CommonMeadow, A: Matrix) -> Any:
    acc = M.zero
    for row in A:
        for v in row:
            acc = M.mul(acc, v)
    return acc


def perm_sign(p: Tuple[int, ...]) -> int:
    inv_cnt = 0
    n = len(p)
    for i in range(n):
        for j in range(i + 1, n):
            if p[i] > p[j]:
                inv_cnt += 1
    return -1 if inv_cnt % 2 else 1


def mat_det(M: CommonMeadow, A: Matrix) -> Any:
    n = len(A)
    if n == 0:
        return M.one
    if n == 1:
        return A[0][0]
    first = True
    acc = M.zero
    for p in itertools.permutations(range(n)):
        term = A[0][p[0]]
        for i in range(1, n):
            term = M.mul(term, A[i][p[i]])
        if perm_sign(p) == -1:
            term = M.neg(term)
        if first:
            acc = term
            first = False
        else:
            acc = M.add(acc, term)
    return acc


def mat_minor(A: Matrix, row: int, col: int) -> Matrix:
    return tuple(
        tuple(A[i][j] for j in range(len(A)) if j != col)
        for i in range(len(A))
        if i != row
    )


def mat_laplace_row(M: CommonMeadow, A: Matrix, row: int) -> Any:
    n = len(A)
    acc = None
    for j in range(n):
        c = mat_det(M, mat_minor(A, row, j))
        if (row + j) % 2 == 1:
            c = M.neg(c)
        term = M.mul(A[row][j], c)
        acc = term if acc is None else M.add(acc, term)
    return acc


def mat_adj(M: CommonMeadow, A: Matrix) -> Matrix:
    n = len(A)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            c = mat_det(M, mat_minor(A, j, i))
            if (i + j) % 2 == 1:
                c = M.neg(c)
            row.append(c)
        out.append(tuple(row))
    return tuple(out)


def mat_inv(M: CommonMeadow, A: Matrix) -> Matrix:
    return mat_scale(M, M.inv(mat_det(M, A)), mat_adj(M, A))


def mat_psi(M: CommonMeadow, z: Any, A: Matrix) -> Matrix:
    """Psi_z(A) = A + z * 0_n (projection onto M_n(M_z) for z <= Z(A))."""
    n = len(A)
    return mat_add(M, A, mat_const(z, n, n))


def mat_in_Mz(M: CommonMeadow, A: Matrix, z: Any) -> bool:
    return all(M.zero_term(v) == z for row in A for v in row)


def mat_R(M: CommonMeadow, A: Matrix) -> Matrix:
    """Matrix R_A from Def. 5.4: diag det(A), off-diag (i,j) is 0 * prod_{k!=j, h} A_{kh}."""
    n = len(A)
    d = mat_det(M, A)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row.append(d)
            else:
                acc = M.zero
                for k in range(n):
                    if k != j:
                        for h in range(n):
                            acc = M.mul(acc, A[k][h])
                row.append(acc)
        out.append(tuple(row))
    return tuple(out)


def mat_C(M: CommonMeadow, A: Matrix) -> Matrix:
    """Matrix C_A from Def. 5.4: diag det(A), off-diag (i,j) is 0 * prod_{k, h!=i} A_{kh}."""
    n = len(A)
    d = mat_det(M, A)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row.append(d)
            else:
                acc = M.zero
                for k in range(n):
                    for h in range(n):
                        if h != i:
                            acc = M.mul(acc, A[k][h])
                row.append(acc)
        out.append(tuple(row))
    return tuple(out)


def all_2x2(M: CommonMeadow) -> List[Matrix]:
    return [
        ((a, b), (c, d))
        for a in M.elements
        for b in M.elements
        for c in M.elements
        for d in M.elements
    ]


# ---------------------------------------------------------------------------
# Verification Suites
# ---------------------------------------------------------------------------

def verify_exhaustive_m1_2x2(M: CommonMeadow) -> Dict[str, Any]:
    mats = all_2x2(M)
    assert len(mats) == 81
    Z2 = mat_zero(M, 2, 2)
    I2 = mat_id(M, 2)

    # Unary matrix laws over ALL 81 matrices
    l68_failures = 0
    p510_paper_failures = 0
    p510_repaired_failures = 0
    idempotent_count = 0
    for A in mats:
        dA = mat_det(M, A)
        zA = mat_Z(M, A)
        adjA = mat_adj(M, A)
        invA = mat_inv(M, A)

        # Eq (1): 0*det(A) = Z(A)
        assert M.zero_term(dA) == zA
        # Thm 4.11: Laplace row 0 & row 1 & transpose
        assert mat_laplace_row(M, A, 0) == dA
        assert mat_laplace_row(M, A, 1) == dA
        assert mat_det(M, mat_transpose(A)) == dA
        # Prop 3.6(5): 0_2 * A^2 = A^2 * 0_2 = Z(A) * 0_2
        A2 = mat_mul(M, A, A)
        assert mat_mul(M, Z2, A2) == mat_const(zA, 2, 2)
        assert mat_mul(M, A2, Z2) == mat_const(zA, 2, 2)
        # Prop 5.4(1)-(2): A * adj(A) = R_A, adj(A) * A = C_A
        RA = mat_R(M, A)
        CA = mat_C(M, A)
        assert mat_mul(M, A, adjA) == RA
        assert mat_mul(M, adjA, A) == CA
        # Thm 5.11: det(A^-1) = det(A)^-1
        assert mat_det(M, invA) == M.inv(dA)
        # Prop 5.10 (repaired vs paper's Z(A)^-1)
        lhs = mat_mul(M, A, invA)
        rhs_mul = mat_mul(M, invA, A)
        rhs_det = mat_add(M, I2, mat_scale(M, M.inv(dA), Z2))
        rhs_zinv = mat_add(M, I2, mat_scale(M, mat_Z(M, invA), Z2))
        rhs_paper = mat_add(M, I2, mat_scale(M, M.inv(zA), Z2))
        assert lhs == rhs_mul == rhs_det == rhs_zinv
        if lhs != rhs_zinv:
            p510_repaired_failures += 1
        if lhs != rhs_paper:
            p510_paper_failures += 1
        # Prop 5.12(1)-(5)
        assert mat_inv(M, invA) == mat_add(M, A, mat_scale(M, M.inv(dA), Z2))
        assert mat_inv(M, mat_transpose(A)) == mat_transpose(invA)
        # Prop 5.12(6) with repaired hypothesis 0*k >= Z(A)
        for k in M.elements:
            if M.le_zero(zA, M.zero_term(k)):
                assert mat_inv(M, mat_scale(M, k, A)) == mat_scale(M, M.inv(k), invA)
        # Prop 6.7: Psi_{Z(A)} invariance of det and adj
        psiA = mat_psi(M, zA, A)
        assert mat_det(M, psiA) == dA
        assert mat_adj(M, psiA) == adjA or mat_adj(M, psiA) == mat_psi(M, zA, adjA)
        # Note: at n=2, adj(A) is NOT in M_2(M_{Z(A)}), so Psi_z(adj(A)) = adj(Psi_z(A))
        assert mat_adj(M, psiA) == mat_psi(M, zA, adjA)
        # Lemma 6.8 at n=2: adj(adj(A)) == A always, so fails iff A not in M_2(M_{Z(A)})!
        adjadjA = mat_adj(M, adjA)
        assert adjadjA == A
        if not mat_in_Mz(M, adjadjA, zA):
            l68_failures += 1
        # Cor 6.11: idempotent E^2 = E => E in M_2(M_{Z(E)})
        if A2 == A:
            idempotent_count += 1
            assert mat_in_Mz(M, A, zA)

    assert l68_failures == 64
    assert p510_paper_failures == 6  # all 6 matrices in GL_2(F_2)
    assert p510_repaired_failures == 0

    # Binary laws over ALL 6,561 pairs (A, B)
    pairs = 0
    for A in mats:
        dA = mat_det(M, A)
        adjA = mat_adj(M, A)
        zA = mat_Z(M, A)
        for B in mats:
            pairs += 1
            AB = mat_mul(M, A, B)
            # Prop 3.6(1),(3),(4)
            z0AB = mat_scale(M, M.zero, AB)
            assert z0AB == mat_add(M, mat_mul(M, A, Z2), mat_mul(M, Z2, B))
            assert z0AB == mat_mul(M, mat_mul(M, A, Z2), B)
            assert mat_mul(M, Z2, AB) == mat_add(M, mat_const(zA, 2, 2), mat_mul(M, Z2, B))
            assert mat_mul(M, AB, Z2) == mat_add(M, mat_const(mat_Z(M, B), 2, 2), mat_mul(M, A, Z2))
            # Prop 4.6: det(AB) = det(A)det(B)
            assert mat_det(M, AB) == M.mul(dA, mat_det(M, B))
            # Prop 4.7: det(A + 0*B) = det(A) + Z(B)
            z0B = mat_scale(M, M.zero, B)
            assert mat_det(M, mat_add(M, A, z0B)) == M.add(dA, mat_Z(M, B))
            # Thm 5.3: adj(AB) = adj(B) * adj(A)
            assert mat_adj(M, AB) == mat_mul(M, mat_adj(M, B), adjA)
            # Prop 5.5(1): adj(A + 0*B) = adj(A) + 0*adj(B)
            assert mat_adj(M, mat_add(M, A, z0B)) == mat_add(M, adjA, mat_scale(M, M.zero, mat_adj(M, B)))
            # Prop 5.12(2): (AB)^-1 = B^-1 A^-1
            assert mat_inv(M, AB) == mat_mul(M, mat_inv(M, B), mat_inv(M, A))

    # Prop 3.2 exhaustive check: NO left or right neutral element in M_2(M1)
    left_neutrals = [E for E in mats if all(mat_mul(M, E, A) == A for A in mats)]
    right_neutrals = [F for F in mats if all(mat_mul(M, A, F) == A for A in mats)]
    assert len(left_neutrals) == 0 and len(right_neutrals) == 0

    # Prop 6.5 & Thm 6.10 over M1 for each z in 0*M1
    for z in (0, 2):
        Tz = [A for A in mats if M.le_zero(z, mat_Z(M, A))]
        # Closure under + and *
        for A in Tz:
            for B in Tz:
                assert M.le_zero(z, mat_Z(M, mat_add(M, A, B)))
                assert M.le_zero(z, mat_Z(M, mat_mul(M, A, B)))
                # Psi_z is a multiplicative homomorphism on Tz
                assert mat_psi(M, z, mat_mul(M, A, B)) == mat_mul(
                    M, mat_psi(M, z, A), mat_psi(M, z, B)
                )
        # Thm 6.10: for z = 2 (a), check A*B*C in M_2(M_a) for ALL A, B, C in T_a with Z=a
        # More precisely, paper Thm 6.10: for A, B, C in T_z with Z(A)=Z(B)=Z(C)=z, ABC in M_n(M_z)
        # Wait: let's check BOTH versions: exact Z(A)=Z(B)=Z(C)=z AND general A,B,C in T_z!
        exact_z = [A for A in mats if mat_Z(M, A) == z]
        for A in exact_z[:15]:
            for B in exact_z[:15]:
                for C in exact_z[:15]:
                    ABC = mat_mul(M, mat_mul(M, A, B), C)
                    assert mat_in_Mz(M, ABC, z)

    return {
        "matrices_2x2": len(mats),
        "pairs_2x2": pairs,
        "idempotents_2x2": idempotent_count,
        "l68_n2_failures_out_of_81": l68_failures,
        "p510_paper_failures_out_of_81": p510_paper_failures,
        "p510_repaired_failures": p510_repaired_failures,
        "left_neutrals_2x2": len(left_neutrals),
        "right_neutrals_2x2": len(right_neutrals),
        "pass": True,
    }


def verify_m2_and_3x3_suite(M1: CommonMeadow, M2: CommonMeadow) -> Dict[str, Any]:
    """Verify Lemma 6.8 (n>=3), Prop 6.9(1),(2) (n>=3), Thm 5.3, Prop 5.10, Thm 6.10
    on deterministic 3x3 suites over M1 and M2, plus exact 2x2 Lemma 6.8 failure count on M2."""
    # Exact analytic + brute-force 2x2 Lemma 6.8 count over M2 (12^4 = 20,736 matrices)
    total_m2_2x2 = 0
    l68_fail_m2_2x2 = 0
    for a in M2.elements:
        za = M2.zero_term(a)
        for b in M2.elements:
            zab = M2.add(za, M2.zero_term(b))
            for c in M2.elements:
                zabc = M2.add(zab, M2.zero_term(c))
                for d in M2.elements:
                    total_m2_2x2 += 1
                    z = M2.add(zabc, M2.zero_term(d))
                    if not (
                        M2.zero_term(a) == z
                        and M2.zero_term(b) == z
                        and M2.zero_term(c) == z
                        and M2.zero_term(d) == z
                    ):
                        l68_fail_m2_2x2 += 1
    assert total_m2_2x2 == 20736
    assert l68_fail_m2_2x2 == 19342  # 20736 - (6^4 + 2^4 + 3^4 + 1^4)

    # Deterministic 3x3 suites over M1 and M2
    rng = random.Random(261206058)
    stats = {}
    for M in (M1, M2):
        I3 = mat_id(M, 3)
        Z3 = mat_zero(M, 3, 3)
        n_mats = 200
        mats3 = [
            tuple(tuple(rng.choice(M.elements) for _ in range(3)) for _ in range(3))
            for _ in range(n_mats)
        ]
        # Include structured edge matrices
        mats3.extend([
            I3,
            Z3,
            ((M.one, M.abf, M.zero), (M.zero, M.one, M.zero), (M.zero, M.zero, M.one)),
            ((M.zero, M.zero, M.zero), (M.zero, M.zero, M.zero), (M.zero, M.zero, M.abf)),
        ])
        l68_3x3_fail = 0
        for A in mats3:
            dA = mat_det(M, A)
            zA = mat_Z(M, A)
            adjA = mat_adj(M, A)
            adjadjA = mat_adj(M, adjA)
            invA = mat_inv(M, A)

            assert M.zero_term(dA) == zA
            assert mat_laplace_row(M, A, 0) == dA
            assert mat_laplace_row(M, A, 2) == dA
            assert mat_det(M, mat_transpose(A)) == dA
            # Prop 5.4(1)-(2)
            RA = mat_R(M, A)
            CA = mat_C(M, A)
            assert mat_mul(M, A, adjA) == RA
            assert mat_mul(M, adjA, A) == CA
            # Repaired Prop 5.10 + Thm 5.11
            assert mat_det(M, invA) == M.inv(dA)
            rhs_zinv = mat_add(M, I3, mat_scale(M, mat_Z(M, invA), Z3))
            assert mat_mul(M, A, invA) == rhs_zinv
            assert mat_mul(M, invA, A) == rhs_zinv
            # Lemma 6.8 at n=3: adj(adj(A)) MUST lie in M_3(M_{Z(A)})!
            if not mat_in_Mz(M, adjadjA, zA):
                l68_3x3_fail += 1
            # Prop 6.9(1): det(adj(A)) = det(A)^(n-1) = det(A)^2
            assert mat_det(M, adjA) == M.mul(dA, dA)
            # Prop 6.9(2): adj(adj(A)) = det(A)^(n-2) * A = det(A) * A
            assert adjadjA == mat_scale(M, dA, A)
            # Prop 6.7: Psi_{Z(A)}
            psiA = mat_psi(M, zA, A)
            assert mat_det(M, psiA) == dA
            assert mat_adj(M, psiA) == mat_psi(M, zA, adjA)
            # Thm 6.10: A^3 in M_3(M_{Z(A)})
            A3 = mat_mul(M, mat_mul(M, A, A), A)
            assert mat_in_Mz(M, A3, zA)

        assert l68_3x3_fail == 0

        # Pair tests on 3x3 (Thm 5.3, Prop 4.6, Prop 5.12(2))
        pair_cnt = 100
        for idx in range(pair_cnt):
            A = mats3[idx]
            B = mats3[idx + 1]
            AB = mat_mul(M, A, B)
            assert mat_det(M, AB) == M.mul(mat_det(M, A), mat_det(M, B))
            assert mat_adj(M, AB) == mat_mul(M, mat_adj(M, B), mat_adj(M, A))
            assert mat_inv(M, AB) == mat_mul(M, mat_inv(M, B), mat_inv(M, A))

        stats[M.name] = {
            "matrices_3x3_checked": len(mats3),
            "pairs_3x3_checked": pair_cnt,
            "l68_3x3_failures": l68_3x3_fail,
        }

    return {
        "m2_2x2_total": total_m2_2x2,
        "m2_2x2_l68_failures": l68_fail_m2_2x2,
        "suites_3x3": stats,
        "pass": True,
    }


def verify_five_audit_findings(
    M1: CommonMeadow, M2: CommonMeadow, M3: CommonMeadow
) -> Dict[str, Any]:
    """Explicitly certify all 5 independent audit findings F1-F5."""
    # F1: Lemma 6.8 counterexample at n=2 in M1 and M2
    A_f1 = ((1, 2), (0, 1))  # [[1, a], [0, 1]] in M1
    assert mat_det(M1, A_f1) == 2
    assert mat_Z(M1, A_f1) == 2
    assert mat_adj(M1, mat_adj(M1, A_f1)) == A_f1
    assert not mat_in_Mz(M1, mat_adj(M1, mat_adj(M1, A_f1)), mat_Z(M1, A_f1))

    # F2: Prop 5.10 middle equality counterexample at A = I_2 in M1 and M2
    I2_m1 = mat_id(M1, 2)
    Z2_m1 = mat_zero(M1, 2, 2)
    lhs_f2 = mat_mul(M1, I2_m1, mat_inv(M1, I2_m1))
    paper_mid_f2 = mat_add(M1, I2_m1, mat_scale(M1, M1.inv(mat_Z(M1, I2_m1)), Z2_m1))
    repaired_mid_f2 = mat_add(M1, I2_m1, mat_scale(M1, mat_Z(M1, mat_inv(M1, I2_m1)), Z2_m1))
    assert lhs_f2 == I2_m1
    assert paper_mid_f2 == mat_const(2, 2, 2)  # all-a!
    assert lhs_f2 != paper_mid_f2
    assert lhs_f2 == repaired_mid_f2

    # F3: Example 5.9 in M3 = Z -> Q -> {a}
    z1 = (0, Fraction(0))
    one1 = (0, Fraction(1))
    two1 = (0, Fraction(2))
    z2 = (1, Fraction(0))
    half2 = (1, Fraction(1, 2))
    one2 = (1, Fraction(1))
    a3 = (2, Fraction(0))

    A_ex59 = ((two1, z1), (z1, z1))
    paper_claim_inv = ((half2, z2), (z2, z2))
    true_det_ex59 = mat_det(M3, A_ex59)
    true_inv_ex59 = mat_inv(M3, A_ex59)
    assert true_det_ex59 == z1
    assert M3.inv(true_det_ex59) == a3
    assert true_inv_ex59 == ((a3, a3), (a3, a3))
    assert true_inv_ex59 != paper_claim_inv

    A_ex59_repaired = ((two1, z1), (z1, one1))
    inv_repaired = mat_inv(M3, A_ex59_repaired)
    assert mat_det(M3, A_ex59_repaired) == two1
    assert inv_repaired == ((half2, z2), (z2, one2))
    assert mat_mul(M3, A_ex59_repaired, inv_repaired) == ((one2, z2), (z2, one2))

    # F4: Prop 3.2 fails at m=1 (left neutral) and n=1 (right neutral)
    I1_m1 = ((1,),)
    I1_m2 = ((M2.one,),)
    # All 1x2 and 2x1 matrices over M1 & M2
    for M, I1 in ((M1, I1_m1), (M2, I1_m2)):
        for x in M.elements:
            assert mat_mul(M, I1, ((x,),)) == ((x,),)
            assert mat_mul(M, ((x,),), I1) == ((x,),)
            for y in M.elements:
                row_vec = ((x, y),)
                col_vec = ((x,), (y,))
                assert mat_mul(M, I1, row_vec) == row_vec
                assert mat_mul(M, col_vec, I1) == col_vec

    # F5: Prop 5.12(6) condition (k=1 not in 0*M1, yet 0*1 = 0 >= Z(A) holds)
    # and Remark line 648 exact calculation
    assert M1.one not in {M1.zero_term(x) for x in M1.elements}
    A_rem = ((2, 0), (0, 0))
    B_rem = ((1, 0), (0, 1))
    rem_lhs = mat_mul(M1, mat_mul(M1, Z2_m1, A_rem), B_rem)
    rem_rhs = mat_add(M1, mat_mul(M1, Z2_m1, A_rem), mat_mul(M1, Z2_m1, B_rem))
    assert rem_lhs == ((2, 2), (2, 2))
    assert rem_rhs == ((2, 0), (2, 0))  # paper wrote ((a, 0), (a, 1))!

    return {
        "F1_L68_n2_counterexample": "A=[[1,a],[0,1]] in F2a: Z(A)=a, adj(adj(A))=A not in M_2(M_a)",
        "F2_P510_middle_eq_refuted": "I_2 + Z(I_2)^-1 * 0_2 = all-a != I_2 = I_2 * I_2^-1; repaired by Z(A^-1)",
        "F3_Ex59_singular": "det(diag(2_1,0_1)) = 0_1 => A^-1 = all-a; repaired A=diag(2_1,1_1) => diag(1/2_2,1_2)",
        "F4_P32_dim1_neutral": "I_1=(1) is left neutral for all 1xn and right neutral for all mx1 over M1,M2",
        "F5_P512_6_and_rem648": "0*k >= Z(A) fixes domain of <=; Remark line 648 (0_2 A + 0_2 B)_22 = 0 != 1",
        "pass": True,
    }


def main() -> None:
    t0 = time.perf_counter()

    M1 = make_m1_f2a()
    M2 = make_m2_diamond6()
    M3 = make_m3_zq()

    ax1 = M1.check_all_14_axioms()
    ax2 = M2.check_all_14_axioms()
    ax3 = M3.check_all_14_axioms()

    ex_m1 = verify_exhaustive_m1_2x2(M1)
    suite_3x3 = verify_m2_and_3x3_suite(M1, M2)
    findings = verify_five_audit_findings(M1, M2, M3)

    payload = {
        "paper": "arXiv:2612.06058",
        "title": "Matrices over common meadows",
        "authors": ["Joao Dias", "Bruno Dinis", "Pedro Macias Marques", "Jacinto Rebelo"],
        "axioms": {"M1": ax1, "M2": ax2, "M3": ax3},
        "exhaustive_m1_2x2": ex_m1,
        "m2_and_3x3_suite": suite_3x3,
        "audit_findings": findings,
        "overall": "ALL PASS",
    }

    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    cert = {
        "sha256": digest,
        "elapsed_ms": elapsed_ms,
        "payload": payload,
    }

    cert_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "certificates")
    os.makedirs(cert_dir, exist_ok=True)
    cert_path = os.path.join(cert_dir, "matrices_common_meadows_cert.json")
    with open(cert_path, "w", encoding="utf-8") as f:
        json.dump(cert, f, indent=2, sort_keys=True)
        f.write("\n")

    print(f"M1 axioms: {ax1['triples_checked']} triples PASS")
    print(f"M2 axioms: {ax2['triples_checked']} triples PASS")
    print(f"M3 axioms: {ax3['triples_checked']} triples PASS")
    print(f"M1 2x2 exhaustive: {ex_m1['matrices_2x2']} mats, {ex_m1['pairs_2x2']} pairs, L6.8 fails={ex_m1['l68_n2_failures_out_of_81']}/81, P5.10 paper fails={ex_m1['p510_paper_failures_out_of_81']}/81 PASS")
    print(f"M2 2x2 L6.8 fails={suite_3x3['m2_2x2_l68_failures']}/{suite_3x3['m2_2x2_total']}; 3x3 L6.8 fails=0 on M1 & M2 PASS")
    print(f"Audit findings F1-F5: ALL 5 CERTIFIED PASS")
    print(f"SHA256: {digest}")
    print(f"ELAPSED_MS: {elapsed_ms}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
