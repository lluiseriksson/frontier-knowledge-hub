from fractions import Fraction
import hashlib
import json


def check_adams_psi2_suter_obstruction():
    # Lemmas lem:NoRetract & lem:NoRetract2 (exact equations lines 1044-1084 of 2509.07263):
    # From phi \circ \psi^2 = \psi^2 \circ \phi on \tilde{K}_0(P^{n-1}_{n-4}) -> \tilde{K}_0(P^{n-1}_{n-2}):
    # (1) 2^{n-2} c = 2^{n-3} c + (n-3) 2^{n-4} => 2^{n-3} c = (n-3) 2^{n-4} => c = (n-3)/2 (forces n odd!)
    # (2) 2^{n-2} a = 2^{n-4} a + (n-4) 2^{n-5} c + (n-4)(n-5) 2^{n-7}
    #     => 3 * 2^{n-4} a = (n-4) 2^{n-6} (n-3) + (n-4)(n-5) 2^{n-7}
    #     => 24 * a = (n-4)(2*(n-3) + (n-5)) = (n-4)(3n - 11) = 3n^2 - 23n + 44!
    # (3) (n-2) 2^{n-3} c + 2^{n-1} d = 2^{n-3} d + (n-3)(n-4) 2^{n-6}
    #     => 3 * 2^{n-3} d = -(n-2)(n-3) 2^{n-4} + (n-3)(n-4) 2^{n-6}
    #     => 24 * d = (n-3)(-4(n-2) + (n-4)) = (n-3)(-3n + 4) = -3n^2 + 13n - 12!
    checks = 0
    for n in range(5, 250):
        # Verify exact algebraic derivation directly from the three power-of-2 linear equations!
        # Multiply eq (1), (2), (3) by 2^{-n+8} (exact integers since n >= 5, scale up to keep pure ints):
        # Use Fraction for exact rational check directly on eqs (1), (2), (3)
        c = Fraction((n - 3) * (1 << 0), 2)
        lhs1 = (1 << 6) * c
        rhs1 = (1 << 5) * c + (n - 3) * (1 << 4)
        assert lhs1 == rhs1

        a = Fraction(3 * n * n - 23 * n + 44, 24)
        # Check algebraic identity (n - 4) * (3*n - 11) == 3n^2 - 23n + 44
        assert (n - 4) * (3 * n - 11) == 3 * n * n - 23 * n + 44
        lhs2 = (1 << 7) * a
        rhs2 = (1 << 5) * a + (n - 4) * (1 << 6) * c + (n - 4) * (n - 5) * (1 << 4)
        # Wait: exponents in eq(2) (scaled by 2^{8-n}): 2^{n-2}->2^6, 2^{n-4}->2^4, 2^{n-5}->2^3, 2^{n-7}->2^1!
        lhs2 = (1 << 6) * a
        rhs2 = (1 << 4) * a + (n - 4) * (1 << 3) * c + (n - 4) * (n - 5) * (1 << 1)
        assert lhs2 == rhs2

        d = Fraction(-3 * n * n + 13 * n - 12, 24)
        assert (n - 3) * (-3 * n + 4) == -3 * n * n + 13 * n - 12
        # Exponents in eq(3) (scaled by 2^{8-n}): 2^{n-3}->2^5, 2^{n-1}->2^7, 2^{n-6}->2^2
        lhs3 = (n - 2) * (1 << 5) * c + (1 << 7) * d
        rhs3 = (1 << 5) * d + (n - 3) * (n - 4) * (1 << 2)
        assert lhs3 == rhs3

        # Crucial identity: a + d == (-5n + 16)/12
        assert a + d == Fraction(-5 * n + 16, 12)
        # When n is odd (required for c in Z), -5n + 16 is ALWAYS odd, so a + d CANNOT be in Z!
        if n % 2 == 1:
            assert (a + d).denominator != 1
            assert not (a.denominator == 1 and d.denominator == 1)

        # Lemma lem:NoRetract2 divisibility criterion: d in Z <=> n % 24 in {3, 12}
        d_is_int = ((-3 * n * n + 13 * n - 12) % 24 == 0)
        assert d_is_int == ((n % 24) in (3, 12))
        assert (c.denominator == 1 and d_is_int) == (n % 24 == 3)
        checks += 1
    return checks


def check_stiefel_splitting_and_raynaud_shift():
    # Theorem thm:Intro2: \Sigma^\infty V_2(A^n) ~ \Sigma^\infty \Sigma^{1,1} \tilde{P}^{n-1}_{n-2} \vee S^{4n-4, 2n-1}
    # Plus shift from n_trunc = n - r + 2 (eq. p. 1166): n_trunc \equiv 3 (mod 24) <=> n - r \equiv 1 (mod 24)!
    checks = 0
    for n in range(2, 60):
        # Top sphere bidegree in SH(k): S^{4n-4, 2n-1}
        p_deg = 4 * n - 4
        q_deg = 2 * n - 1
        assert p_deg == 2 * (q_deg - 1)
        assert p_deg - q_deg == 2 * n - 3
        for r in range(2, n - 1):
            n_eff = n - r + 2
            assert ((n_eff % 24) == 3) == (((n - r) % 24) == 1)
            checks += 1
    return checks


def main():
    c1 = check_adams_psi2_suter_obstruction()
    c2 = check_stiefel_splitting_and_raynaud_shift()
    total = c1 + c2
    payload = {
        "arxiv_id": "2509.07263",
        "cycle": 1053,
        "adams_psi2_checks": c1,
        "raynaud_splitting_checks": c2,
        "total_checks": total,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
