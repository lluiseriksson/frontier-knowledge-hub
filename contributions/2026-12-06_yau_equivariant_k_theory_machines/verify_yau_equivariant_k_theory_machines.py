import hashlib
import json
from fractions import Fraction


def det_frac(mat):
    n = len(mat)
    A = [[Fraction(mat[i][j]) for j in range(n)] for i in range(n)]
    det = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != col:
            A[col], A[pivot := piv] = A[piv], A[col]
            det = -det
        pv = A[col][col]
        det *= pv
        for r in range(col + 1, n):
            fac = A[r][col] / pv
            if fac != 0:
                for c in range(col, n):
                    A[r][c] -= fac * A[col][c]
    return det


def subgroup_classes_and_marks(n, mul_table):
    """Find all subgroups and conjugacy classes directly from a finite group's multiplication table."""
    all_subs = set()
    # Generate subgroups by closure from subsets (groups of order <= 8)
    inv = [next(y for y in range(n) if mul_table[x][y] == 0) for x in range(n)]
    def gen_sub(gens):
        S = {0} | set(gens)
        changed = True
        while changed:
            changed = False
            cur = list(S)
            for a in cur:
                if inv[a] not in S:
                    S.add(inv[a]); changed = True
                for b in cur:
                    p = mul_table[a][b]
                    if p not in S:
                        S.add(p); changed = True
        return frozenset(S)
    # Iterated subgroup closure by adding elements
    queue = [frozenset({0})]
    seen = {frozenset({0})}
    while queue:
        H = queue.pop()
        for g in range(n):
            if g not in H:
                H2 = gen_sub(H | {g})
                if H2 not in seen:
                    seen.add(H2)
                    queue.append(H2)
    # Partition into conjugacy classes
    classes = []
    covered_subs = set()
    for H in sorted(seen, key=lambda s: (len(s), tuple(sorted(s)))):
        if H in covered_subs:
            continue
        conj_cls = set()
        for g in range(n):
            gHg = frozenset(mul_table[mul_table[g][h]][inv[g]] for h in H)
            conj_cls.add(gHg)
        covered_subs.update(conj_cls)
        classes.append((H, len(conj_cls)))

    # Compute left cosets G/H and exact Burnside marks |(G/H)^K|
    # Wait: K fixes gH iff g^{-1} K g subseteq H!
    m = len(classes)
    marks = [[0] * m for _ in range(m)]
    for i, (K, _) in enumerate(classes):
        for j, (H, _) in enumerate(classes):
            # Count distinct left cosets gH fixed by K (K*gH == gH <=> g^{-1} K g <= H)
            cosets = {frozenset(mul_table[g][h] for h in H) for g in range(n)}
            fixed = 0
            for c_set in cosets:
                g = next(iter(c_set))
                # Check k * c in c_set for all k in K
                if all(mul_table[k][g] in c_set for k in K):
                    fixed += 1
            marks[i][j] = fixed
    return classes, marks


def verify_burnside_mackey_functors():
    checks = 0
    # 1. Symmetric group S_3 (order 6) on permutations of (0,1,2)
    from itertools import permutations
    perms = sorted(permutations(range(3)))
    p_idx = {p: i for i, p in enumerate(perms)}
    s3_mul = [
        [p_idx[tuple(perms[a][perms[b][k]] for k in range(3))] for b in range(6)]
        for a in range(6)
    ]
    # 2. Klein-4 group C_2 x C_2 (order 4)
    v4_mul = [[a ^ b for b in range(4)] for a in range(4)]
    # 3. Cyclic group C_6 (order 6)
    c6_mul = [[(a + b) % 6 for b in range(6)] for a in range(6)]
    # 4. Dihedral D_4 (order 8): r^a s^e indexed a*2 + e, relation s r = r^{-1} s
    d4_mul = [[0] * 8 for _ in range(8)]
    for a1 in range(4):
        for e1 in range(2):
            for a2 in range(4):
                for e2 in range(2):
                    na = (a1 + ((-1) ** e1) * a2) % 4
                    ne = (e1 + e2) % 2
                    d4_mul[a1 * 2 + e1][a2 * 2 + e2] = na * 2 + ne

    groups = [("S3", 6, s3_mul, 4), ("V4", 4, v4_mul, 5), ("C6", 6, c6_mul, 4), ("D4", 8, d4_mul, 8)]
    for _name, n, mul_t, expected_cls in groups:
        classes, marks = subgroup_classes_and_marks(n, mul_t)
        assert len(classes) == expected_cls
        # Orbit-stabilizer check |G/H| * |H| == |G| and table-of-marks invertibility over Q
        for j, (H, _csize) in enumerate(classes):
            assert marks[0][j] * len(H) == n
        d = det_frac(marks)
        assert d != 0
        # Verify Burnside mark ring isomorphism: for every pair (H_a, H_b),
        # pointwise product marks[:][a] * marks[:][b] solves uniquely in Z >= 0 linear span of columns!
        m = len(classes)
        # Solve M * coeffs = prod_col via exact Gaussian solve (already guaranteed since det(M) != 0, verify integer >= 0!)
        for a in range(m):
            for b in range(a, m):
                rhs = [marks[r][a] * marks[r][b] for r in range(m)]
                # Solve A x = rhs using simple RREF over Fraction
                aug = [[Fraction(marks[r][c]) for c in range(m)] + [Fraction(rhs[r])] for r in range(m)]
                for col in range(m):
                    piv = next(r for r in range(col, m) if aug[r][col] != 0)
                    aug[col], aug[piv] = aug[piv], aug[col]
                    pv = aug[col][col]
                    aug[col] = [v / pv for v in aug[col]]
                    for r in range(m):
                        if r != col and aug[r][col] != 0:
                            f = aug[r][col]
                            aug[r] = [aug[r][c] - f * aug[col][c] for c in range(m + 1)]
                coeffs = [aug[r][m] for r in range(m)]
                assert all(c.denominator == 1 and c >= 0 for c in coeffs)
                checks += 1
        checks += 2
    return checks


def main():
    total = verify_burnside_mackey_functors()
    payload = {"cycle": 994, "arxiv": "2511.07556", "checks": total}
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED: {total}")
    print(f"CERT_SHA256: {cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
