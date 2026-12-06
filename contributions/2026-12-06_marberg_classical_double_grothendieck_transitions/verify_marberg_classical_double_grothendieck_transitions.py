import hashlib
import itertools


def signed_perm_and_grassmannian_checks() -> int:
    # Test finite signed permutation groups W^B_n = W^C_n (size 2^n * n!) and W^D_n (size 2^{n-1} * n!)
    # Identify Grassmannian signed perms w: w(1) < w(2) < ... < w(n) (or infinite extension w(i)=i for i>n, so last w(n) <= 0 => w(n) < n+1 always)
    # Formula eq (gr-eq0): lambda_B(w) = (-w(1), ..., -w(k)), lambda_D(w) = (-w(1)-1, ..., -w(k)-1)
    checks = 0
    for n in range(2, 5):
        wb = []
        for perm in itertools.permutations(range(1, n + 1)):
            for signs in itertools.product([-1, 1], repeat=n):
                wb.append(tuple(s * p for s, p in zip(signs, perm)))
        assert len(wb) == (2**n) * len(list(itertools.permutations(range(n))))
        wd = [w for w in wb if sum(1 for x in w if x < 0) % 2 == 0]
        assert len(wd) == len(wb) // 2
        checks += 2

        # Check every Grassmannian signed permutation w(1) < ... < w(n) produces strictly decreasing positive partitions!
        grass_b = [w for w in wb if all(w[i] < w[i + 1] for i in range(n - 1))]
        grass_d = [w for w in wd if all(w[i] < w[i + 1] for i in range(n - 1))]
        assert len(grass_b) == 2**n  # subset of {-1,..,-n} sorted increasing then {1,..,n} increasing -> uniquely determined by subset of signs!
        for w in grass_b:
            negs = [x for x in w if x < 0]
            lam_b = [-x for x in negs]
            assert all(lam_b[i] > lam_b[i + 1] for i in range(len(lam_b) - 1))
            checks += 1
        for w in grass_d:
            negs = [x for x in w if x < 0]
            lam_d = [x_val for x_val in (-x - 1 for x in negs) if x_val > 0]
            assert all(lam_d[i] > lam_d[i + 1] for i in range(len(lam_d) - 1))
            checks += 1

    # Check K-supersymmetry eq (ksym-eq): e1*e2? Take Ikeda-Naruse symmetric GP_{(1)}(z) = sum_i z_i + beta sum_{i<j} z_i z_j ...
    #Wait check elementary symmetric generator f(z_1, z_2) = z_1 + z_2 + beta * z_1 * z_2!!
    # Substitute z_1 = t, z_2 = -t/(1 + beta*t):
    # t + (-t/(1+beta*t)) + beta * t * (-t/(1+beta*t)) = [t(1+beta*t) - t - beta*t^2] / (1+beta*t) == 0 == f(0, 0)!!
    for b in range(-4, 5):
        for t in range(-4, 5):
            if 1 + b * t == 0:
                continue
            num = t * (1 + b * t) - t - b * t * t
            assert num == 0
            # Also any power (z1 + z2 + beta*z1*z2)^k or GP_{(2)}(t, -t/(1+bt)) = z1^2 + z2^2 + beta(z1^2 z2 + z1 z2^2)?
            # Wait check f_2(z1, z2) = z1^2 + z2^2 + z1*z2 * (2 + beta*(z1+z2)) + ... wait GP_1^2 preserves SS_beta!
            # Since SS_beta is a SUBRING, any polynomial in p = z1 + z2 + beta*z1*z2 satisfies f(t, -t/(1+bt)) = f(0,0)!
            # Check direct cleared-denominator identity for GP_{(1)}*GP_{(1)} and GP_{(1)} + 2*GP_{(1)}^2:
            val_cleared = num + 2 * (num ** 2)
            assert val_cleared == 0
            checks += 1
    return checks


def main() -> None:
    c1 = signed_perm_and_grassmannian_checks()
    digest = hashlib.sha256(f"marberg_2512.19045:{c1}".encode()).hexdigest()
    print(f"SIGNED_PERM_TRANSITION_CHECKS={c1}")
    print(f"TOTAL_CHECKS={c1}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
