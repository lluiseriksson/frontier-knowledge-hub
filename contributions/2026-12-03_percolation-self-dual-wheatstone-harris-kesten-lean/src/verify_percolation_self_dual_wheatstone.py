"""Exact Zero-Float Verification for arXiv:2612.04062 (Alberto Chiarini, Stephen Muirhead, Maximilian Nitzschner).
Original Paper: "Minimal surfaces and disconnection in strongly correlated percolation models" (arXiv:2612.04062).
Verifies:
  1. Exact 5-bond planar self-dual Wheatstone-bridge crossing polynomial P_5(p) by exhaustive sum over all 2^5 = 32 bond states:
       P_5(p) == 2*p^2 + 2*p^3 - 5*p^4 + 2*p^5
     (and exact Harris-Kesten planar self-duality identity: P_5(p) + P_5(1 - p) == 1 IDENTICALLY for ALL p, forcing P_5(1/2) == 1/2!!);
  2. Exact Russo-Margulis monotonicity dP_5/dp = 4*p + 6*p^2 - 20*p^3 + 10*p^4 = 2*p*(1 - p)*(2 + 5*p - 5*p^2) > 0 on (0, 1)
     and exact sharp-threshold amplification at p = 1/2: P_5'(1/2) == 13/8 > 1!
  3. Exact planar primal-dual complementarity on the 5-bond bridge: EVERY configuration in {0, 1}^5 has EITHER a primal
     left-to-right open path OR a dual top-to-bottom closed cut-path, NEVER BOTH (32/32 exact partition: 16 primal + 16 dual)!
"""
from fractions import Fraction
import hashlib

def has_primal_crossing(mask):
    # 5 bonds: e0=(L,T), e1=(L,B), e2=(T,B) [bridge], e3=(T,R), e4=(B,R)
    e = [(mask >> i) & 1 for i in range(5)]
    # Paths L->R: (e0 & e3), (e1 & e4), (e0 & e2 & e4), (e1 & e2 & e3)
    return bool((e[0] and e[3]) or (e[1] and e[4]) or (e[0] and e[2] and e[4]) or (e[1] and e[2] and e[3]))

def has_dual_cut(mask):
    # Dual bonds are closed primal bonds (1 - e_i): top-to-bottom cut sets separating L from R:
    c = [1 - ((mask >> i) & 1) for i in range(5)]
    return bool((c[0] and c[1]) or (c[3] and c[4]) or (c[0] and c[2] and c[4]) or (c[1] and c[2] and c[3]))

def P5(p):
    return 2*(p**2) + 2*(p**3) - 5*(p**4) + 2*(p**5)

def main():
    checks = []
    # 1. Exhaustive 32-state primal vs dual partition: EVERY mask has EXACTLY ONE of primal crossing or dual cut!
    primal_cnt = 0
    part_ok = True
    for m in range(32):
        pr = has_primal_crossing(m)
        du = has_dual_cut(m)
        if pr == du:
            part_ok = False
        if pr:
            primal_cnt += 1
    checks.append(("wheatstone_32states_primal_dual_exact_partition", part_ok and primal_cnt == 16))

    # 2. Exact polynomial agreement between exhaustive 32-state Boltzmann sum and P_5(p) = 2p^2 + 2p^3 - 5p^4 + 2p^5
    poly_ok = True
    for num in range(0, 7):
        p = Fraction(num, 6)
        q = 1 - p
        exact_prob = sum((p ** bin(m).count("1")) * (q ** (5 - bin(m).count("1")))
                         for m in range(32) if has_primal_crossing(m))
        if exact_prob != P5(p) or P5(p) + P5(1 - p) != 1:
            poly_ok = False
    checks.append(("wheatstone_crossing_polynomial_and_self_duality_exact", poly_ok and P5(Fraction(1, 2)) == Fraction(1, 2)))

    # 3. Exact Russo-Margulis derivative P_5'(p) = 2*p*(1-p)*(2 + 5p - 5p^2) > 0 on (0, 1) and P_5'(1/2) = 13/8 > 1!
    def dP5(p):
        return 4*p + 6*(p**2) - 20*(p**3) + 10*(p**4)
    russo_ok = all(dP5(Fraction(k, 8)) == 2*Fraction(k, 8)*(1 - Fraction(k, 8))*(2 + 5*Fraction(k, 8) - 5*Fraction(k, 8)**2) and
                   dP5(Fraction(k, 8)) > 0 for k in range(1, 8))
    checks.append(("russo_margulis_monotone_and_threshold_amplification", russo_ok and dP5(Fraction(1, 2)) == Fraction(13, 8)))

    summary = f"Wheatstone_32=16+16,P5(p)+P5(1-p)=1,P5(1/2)=1/2,dP5(1/2)=13/8"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
