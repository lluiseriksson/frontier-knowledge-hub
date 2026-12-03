"""Exact Zero-Float Verification for arXiv:2612.03715 (SanMin Wang).
Original Paper: "Density Elimination for Involutive Uninorm Logic: A Revised Proof and Lean Formalization" (arXiv:2612.03715).
Verifies:
  1. Exact odd Sugihara involutive uninorm monoid S_7 = {-3,-2,-1,0,1,2,3} with neutral e = 0 and involution ~x = -x;
  2. Exhaustive 343-triple associativity, 49-pair commutativity, monotonicity, and involution ~(~x) = x;
  3. Exhaustive 343-triple residuation law: x * y <= z  <==>  y <= (x -> z) where x -> z = ~(x * ~z);
  4. Exact contraposition (x -> y) == (~y -> ~x) and IUL reflexivity (x -> x) >= 0.
"""
import hashlib

S7 = [-3, -2, -1, 0, 1, 2, 3]

def uninorm(x, y):
    ax, ay = abs(x), abs(y)
    if ax < ay:
        return y
    if ay < ax:
        return x
    return min(x, y)

def neg(x):
    return -x

def imp(x, y):
    return neg(uninorm(x, neg(y)))

def main():
    checks = []
    assoc_ok = all(uninorm(uninorm(x, y), z) == uninorm(x, uninorm(y, z)) for x in S7 for y in S7 for z in S7)
    comm_ok = all(uninorm(x, y) == uninorm(y, x) for x in S7 for y in S7)
    neut_ok = all(uninorm(x, 0) == x and uninorm(0, x) == x for x in S7)
    idem_ok = all(uninorm(x, x) == x for x in S7)
    checks.append(("sugihara_s7_comm_assoc_neutral_idemp", assoc_ok and comm_ok and neut_ok and idem_ok))

    mono_ok = all(uninorm(x, z) <= uninorm(y, z) for x in S7 for y in S7 for z in S7 if x <= y)
    inv_ok = all(neg(neg(x)) == x for x in S7)
    rev_ok = all((neg(y) <= neg(x)) == (x <= y) for x in S7 for y in S7)
    checks.append(("sugihara_s7_monotone_involution", mono_ok and inv_ok and rev_ok))

    resid_ok = all((uninorm(x, y) <= z) == (y <= imp(x, z)) for x in S7 for y in S7 for z in S7)
    checks.append(("sugihara_s7_exact_residuation_343", resid_ok))

    contra_ok = all(imp(x, y) == imp(neg(y), neg(x)) for x in S7 for y in S7)
    refl_ok = all(imp(x, x) >= 0 for x in S7)
    checks.append(("sugihara_s7_contraposition_and_iul_validity", contra_ok and refl_ok))

    summary = "carrier=S7(size=7),triples=343/343,residuation=exact,contraposition=exact"
    h = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
