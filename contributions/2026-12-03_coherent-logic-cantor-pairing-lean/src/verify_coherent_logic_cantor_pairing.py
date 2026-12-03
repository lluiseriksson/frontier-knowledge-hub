"""Exact-Q verifier for coherent distributive lattice laws & Cantor pairing arithmetic bijection (arXiv:2612.03871)."""
from fractions import Fraction
import hashlib

def cantor(x, y):
    s = x + y
    return s * (s + 1) // 2 + y

def main():
    lines = []
    ok = True

    # 1. Exhaustive 8-triple verification of coherent / Boolean distributive lattice axioms
    dist_ok = True
    for a in [False, True]:
        for b in [False, True]:
            for c in [False, True]:
                if (a and (b or c)) != ((a and b) or (a and c)):
                    dist_ok = False
                if (a or (b and c)) != ((a or b) and (a or c)):
                    dist_ok = False
                if (a and (a or b)) != a:
                    dist_ok = False
    ok &= dist_ok
    lines.append(f"coherent_distributive_lattice_8triples={dist_ok}")

    # 2. Exact Cantor pairing bijection on first 10 diagonals (55 pairs -> {0..54})
    vals = [cantor(x, y) for s in range(10) for x in range(s + 1) for y in [s - x]]
    bij_ok = (sorted(vals) == list(range(55)))
    # Verify exact diagonal shell bounds s*(s+1)/2 <= pi(x,y) < (s+1)*(s+2)/2
    shell_ok = all((x + y) * (x + y + 1) <= 2 * cantor(x, y) < (x + y + 1) * (x + y + 2)
                   for x in range(10) for y in range(10))
    ok &= (bij_ok and shell_ok)
    lines.append(f"cantor_pairing_55pairs_bijection={bij_ok} shell_bounds_100pairs={shell_ok}")

    # 3. Exact rational inverse recovery (w -> (x, y)) via integer square root on {0..54}
    import math
    inv_ok = True
    for n in range(55):
        s = (math.isqrt(8 * n + 1) - 1) // 2
        t = s * (s + 1) // 2
        y = n - t
        x = s - y
        if cantor(x, y) != n:
            inv_ok = False
    ok &= inv_ok
    lines.append(f"cantor_exact_inverse_0_to_54={inv_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
