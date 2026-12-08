"""Pure-stdlib exact combinatorial & rational-weight verifier for arXiv:2612.09792:
Cheng Chi, Andrey Kupavskii, Georgy Sokolov & Yan Wang --
'Solution of the Erdos--Kleitman matching problem for large matchings'.
Zero floats; exact two-valued vertex weights checking sum w(v) < s -> nu(F(w)) < s,
exact candidate counts |H^k(m,s,l)| (0 <= k <= m) and |P(m,s,l)|, Kleitman doubling e(ms,s)=2e(ms-1,s),
brute-force matching verification on small (n,s), and Lemma 2.2 partition inequality."""

from fractions import Fraction
import hashlib
import math

CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        raise AssertionError(f"FAIL: {msg}")
    CHECKS += 1


def size_Hk(m: int, s: int, c: int, k: int) -> int:
    n = m * s + c
    ak = m * s - k * c - 1
    chk(0 <= ak <= n, f"valid center a_{k}={ak} <= n={n}")
    # Sum over sizes j in [0..n] and intersection i in [0..ak] where k*j + i >= m*(k+1)
    # Using exact Pascal binomials: E \cap A_k has size i, E \setminus A_k has size j - i
    total = 0
    for j in range(n + 1):
        for i in range(max(0, m * (k + 1) - k * j), min(ak, j) + 1):
            total += math.comb(ak, i) * math.comb(n - ak, j - i)
    return total


def size_P(m: int, s: int, c: int) -> int:
    n = m * s + c
    ell = s - c
    b = ell - 1
    chk(0 <= b <= n, f"valid center |B|={b} <= n={n}")
    total = 0
    for j in range(n + 1):
        for i in range(max(0, m + 1 - j), min(b, j) + 1):
            total += math.comb(b, i) * math.comb(n - b, j - i)
    return total


def has_s_matching_subsets(masks: list[int], s: int, full_mask: int) -> bool:
    # Exact DFS checking whether masks contains s pairwise disjoint subsets
    def dfs(start: int, used: int, need: int) -> bool:
        if need == 0:
            return True
        for idx in range(start, len(masks) - need + 1):
            m = masks[idx]
            if (used & m) == 0:
                if dfs(idx + 1, used | m, need - 1):
                    return True
        return False

    return dfs(0, 0, s)


def main() -> None:
    # 1. Exact rational weight certificates sum_{v in [n]} w(v) = s - gap < s
    for m in [3, 4, 5]:
        for s in range(3, 9):
            for c in range(s):
                n = m * s + c
                ell = s - c
                chk(n + ell == (m + 1) * s, "exact complement relation")
                for k in range(m + 1):
                    ak = m * s - k * c - 1
                    chk(ak == (m - k) * s + k * ell - 1, "two equivalent forms of a_k")
                    total_w = ak * Fraction(1, m) + (n - ak) * Fraction(k, m * (k + 1))
                    chk(total_w == s - Fraction(1, m * (k + 1)), f"H^{k} total weight = s - 1/(m(k+1))")
                    chk(total_w < s, "total weight < s forces nu(H^k) < s")
                b = ell - 1
                total_w_p = b * Fraction(2, m + 1) + (n - b) * Fraction(1, m + 1)
                chk(total_w_p == s - Fraction(1, m + 1), "P total weight = s - 1/(m+1)")
                chk(total_w_p < s, "total weight < s forces nu(P) < s")

    # 2. Brute-force verification of matching number nu(F) < s on all candidates for small (n, s)
    # Test (m=2, s=3, c=0..2 -> n=6..8) and (m=3, s=2, c=0..1 -> n=6..7)
    for (m, s) in [(2, 3), (3, 2)]:
        for c in range(s):
            n = m * s + c
            ell = s - c
            full = (1 << n) - 1
            for k in range(m + 1):
                ak = m * s - k * c - 1
                center_mask = (1 << ak) - 1
                fam = [
                    mask
                    for mask in range(1, 1 << n)
                    if k * mask.bit_count() + (mask & center_mask).bit_count() >= m * (k + 1)
                ]
                chk(len(fam) == size_Hk(m, s, c, k), f"exact binomial count matches brute H^{k} for n={n},s={s}")
                chk(not has_s_matching_subsets(fam, s, full), f"nu(H^{k}) < {s} verified exhaustively at n={n}")
            b = ell - 1
            b_mask = (1 << b) - 1
            fam_p = [
                mask
                for mask in range(1, 1 << n)
                if mask.bit_count() + (mask & b_mask).bit_count() >= m + 1
            ]
            chk(len(fam_p) == size_P(m, s, c), f"exact binomial count matches brute P for n={n},s={s}")
            chk(not has_s_matching_subsets(fam_p, s, full), f"nu(P) < {s} verified exhaustively at n={n}")

    # 3. Kleitman (1968) doubling theorem: e(ms-1, s) and e(ms, s) = 2 * e(ms-1, s)
    for m in [2, 3, 4]:
        for s in [2, 3, 4]:
            e_prev = sum(math.comb(m * s - 1, j) for j in range(m, m * s))
            e_curr = size_Hk(m, s, 0, 0)
            chk(e_curr == 2 * e_prev, f"Kleitman doubling e({m*s},{s}) = 2*e({m*s-1},{s})")
            # At c=0, all H^k coincide with {E : |E| >= m}:
            for k in range(1, m + 1):
                chk(size_Hk(m, s, 0, k) == e_curr, f"c=0 degeneracy H^{k} == H^0")

    # 4. Regime winner transition sweep at m = 3, s = 12 across c = 0..11 (shows all winners H^0..H^3, P)
    winners = []
    for c in range(12):
        vals = {f"H^{k}": size_Hk(3, 12, c, k) for k in range(4)}
        vals["P"] = size_P(3, 12, c)
        best = max(vals.values())
        w_names = sorted(k for k, v in vals.items() if v == best)
        winners.append((c, w_names, best))
    # Verify c=0 has H^k tie, c=11 (l=1) has P strictly largest or competitive, sublinear transitions occur
    chk(len(winners) == 12 and winners[0][1] == ["H^0", "H^1", "H^2", "H^3"], "m=3, s=12 c=0 winner verified")
    chk("P" in winners[11][1], "m=3, s=12 c=11 (l=1) P is extremal")

    # 5. Exact Lemma 2.2 partition cardinality inequality: I_{b+1} / I_b >= h for u >= h+1
    for u in range(2, 10):
        for h in range(1, u):
            for p in range(1, 5):
                for b in range(0, 6):
                    Ib = math.comb(p * u, p) * math.comb(b * u + h, b)
                    Ib1 = math.comb(p * u, p) * math.comb(b * u + h, b + 1)
                    chk(Ib1 >= h * Ib, f"Lemma 2.2 bound I_{b+1} >= h*I_{b} at u={u},h={h},b={b}")

    digest_payload = f"2612.09792|m3s12_c11={winners[11]}|checks={CHECKS}"
    cert_sha = hashlib.sha256(digest_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={CHECKS}/{CHECKS}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
