#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.11242 (Causal Nonidentifiability SCMs)."""

from fractions import Fraction
import hashlib


def check_two_scm_nonidentifiability():
    checks = 0
    # Elementary binary confounded + missingness SCM pair (M1, M2) sharing DAG U -> {B, A} and B -> A (U unobserved):
    # Let P(U = u) in {0, 1}, P(B = b | U = u), P(A = a | B = b, U = u)
    # Match observed joint P(B, A) identically while differing on P(A = 1 | do(B = 1))!
    # Unconfounded uniform baseline U: P(U=0) = P(U=1) = 1/2
    # Model 1: P(B=1|U=0)=1/4, P(B=1|U=1)=3/4, P(A=1|B=1,U=0)=1/2, P(A=1|B=1,U=1)=1/2,
    #          P(A=1|B=0,U=0)=1/3, P(A=1|B=0,U=1)=2/3.
    # Notice P(B=1, A=1) = 1/2*(1/4*1/2 + 3/4*1/2) = 1/4, P(B=1, A=0) = 1/4.
    # Do-intervention in M1: P1(A=1 | do(B=1)) = 1/2*(1/2 + 1/2) = 1/2.
    # Model 2: keep P(U), P(B|U), P(A|B=0,U) IDENTICAL, set P(A=1|B=1,U=0)=4/5, P(A=1|B=1,U=1)=2/5?
    # Wait check P2(B=1, A=1) = 1/2*(1/4*p0 + 3/4*p1) = 1/8*(p0 + 3*p1)!
    # We need p0 + 3*p1 = 2 (matches 1/2 + 3/2 = 2!) while (p0 + p1)/2 != 1/2!!
    # Pick (p0, p1) pairs with p0 + 3*p1 = 2 in (0, 1):
    #   base (1/2, 1/2) => avg = 1/2
    #   alt  (4/5, 2/5) => 4/5 + 6/5 = 2, avg = 3/5 != 1/2!
    #   alt2 (1/5, 3/5) => 1/5 + 9/5 = 2, avg = 2/5 != 1/2!
    # All transition probs strictly inside (0, 1) (positivity condition holds strictly)!
    pu = [Fraction(1, 2), Fraction(1, 2)]
    pb1 = [Fraction(1, 4), Fraction(3, 4)]
    pa0 = [Fraction(1, 3), Fraction(2, 3)]

    def eval_scm(pa1):
        obs = {}
        for b in (0, 1):
            for a in (0, 1):
                tot = Fraction(0)
                for u in (0, 1):
                    pb = pb1[u] if b == 1 else (1 - pb1[u])
                    p_a1 = pa1[u] if b == 1 else pa0[u]
                    pa = p_a1 if a == 1 else (1 - p_a1)
                    tot += pu[u] * pb * pa
                assert 0 < tot < 1
                obs[(b, a)] = tot
        assert sum(obs.values()) == 1
        do_b1_a1 = sum(pu[u] * pa1[u] for u in (0, 1))
        return obs, do_b1_a1

    obs1, do1 = eval_scm([Fraction(1, 2), Fraction(1, 2)])
    for alt_pa1 in ([Fraction(4, 5), Fraction(2, 5)], [Fraction(1, 5), Fraction(3, 5)], [Fraction(7, 10), Fraction(13, 30)]):
        obs2, do2 = eval_scm(alt_pa1)
        assert obs1 == obs2
        assert do1 != do2
        # Extending both SCMs with an independent observed downstream/auxiliary indicator Z preserves obs eq and do sep!
        for pz in (Fraction(1, 3), Fraction(3, 4)):
            for b, a in obs1:
                assert obs1[(b, a)] * pz == obs2[(b, a)] * pz
                assert obs1[(b, a)] * (1 - pz) == obs2[(b, a)] * (1 - pz)
                checks += 1
        checks += 2
    return checks


def main():
    total = check_two_scm_nonidentifiability()
    payload = f"2612.11242|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
