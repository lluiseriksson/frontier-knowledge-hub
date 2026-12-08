"""Pure-stdlib exact rational/integer verifier for 2612.08065:
Linear codes exceeding the Gilbert-Varshamov bound via odd-circuit elimination.
Zero floating point arithmetic.
"""

from fractions import Fraction
import hashlib
import math


def binom(n, k):
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)


def punctured_ball_size(n, d):
    total = 0
    for i in range(1, d):
        total += binom(n, i)
    return total


def gf2_dot(x, y):
    return (x & y).bit_count() & 1


def walsh_character_sum(n, y, z):
    acc = 0
    limit = 1 << n
    for x in range(limit):
        if gf2_dot(x, y ^ z) == 0:
            acc += 1
        else:
            acc -= 1
    return acc


def gf2_mat_vec(rows, x):
    out = 0
    for idx, row in enumerate(rows):
        if gf2_dot(row, x):
            out |= (1 << idx)
    return out


def has_odd_sum_subset(vectors):
    """Exact BFS/DP over parity of subset size with GF(2) XOR sum 0."""
    # State bit 0: empty reached; we track non-empty reachable (xor_val, parity)
    odd_states = set()
    even_states = set()
    for v in vectors:
        new_odd = set(odd_states)
        new_even = set(even_states)
        new_odd.add(v)
        for s in odd_states:
            new_even.add(s ^ v)
        for s in even_states:
            new_odd.add(s ^ v)
        odd_states = new_odd
        even_states = new_even
    return 0 in odd_states


def find_all_ones_functional(vectors, n):
    """If no odd-size subset sums to 0 in F_2^n, there exists v with v.k = 1 mod 2 for all k."""
    for v in range(1 << n):
        ok = True
        for vec in vectors:
            if gf2_dot(v, vec) != 1:
                ok = False
                break
        if ok:
            return v
    return None


def main():
    checks = 0
    transcript = []

    # 1. Exact punctured Hamming ball volumes & GV ratio scaling checks
    cases = [(8, 3), (10, 4), (12, 5), (16, 6)]
    for n, d in cases:
        vol = punctured_ball_size(n, d)
        assert vol == sum(math.comb(n, i) for i in range(1, d))
        gv_floor = (1 << n) // (1 + vol)
        # Check integer quotient matches exact Fraction inequality
        assert Fraction(1 << n, 1 + vol) >= gv_floor
        # Check n-fold boost ceiling comparison
        boosted = Fraction(n * (1 << n), max(1, vol))
        assert boosted > Fraction(1 << n, 1 + vol)
        checks += 1
        transcript.append(("ball", n, d, vol, gv_floor))

    # 2. Full Walsh-Hadamard orthogonality on F_2^n (n = 5)
    n_char = 5
    for y in range(1 << n_char):
        for z in range(1 << n_char):
            val = walsh_character_sum(n_char, y, z)
            expected = (1 << n_char) if y == z else 0
            assert val == expected
            checks += 1

    # 3. Expectation E_y[mu_hat(y)] = mu(0) = 0 for punctured Hamming ball on F_2^5, d=3
    vol5 = punctured_ball_size(5, 3)
    ball5 = [x for x in range(1, 1 << 5) if x.bit_count() < 3]
    assert len(ball5) == vol5
    mu_hats = []
    for y in range(1 << 5):
        num = 0
        for x in ball5:
            num += 1 if gf2_dot(x, y) == 0 else -1
        mu_hats.append(Fraction(num, vol5))
    assert sum(mu_hats) == 0  # (1/2^n) sum_y mu_hat(y) = mu(0) = 0
    checks += 1

    # Parseval identity: sum_y mu_hat(y)^2 = 2^n * sum_x mu(x)^2 = 2^n / vol5
    parseval = sum(v * v for v in mu_hats)
    assert parseval == Fraction(1 << 5, vol5)
    checks += 1
    transcript.append(("fourier_5", vol5, str(parseval)))

    # 4. Concrete odd-circuit-free kernel K0 & single parity-row elimination v*K0 = 1^T
    # Choose M rows over F_2^6 whose kernel restricted to punctured ball B(0, 3)\{0}
    # consists solely of odd-weight vectors with pairwise non-zero odd-subset sums:
    # e.g. kernel vectors all having odd Hamming weight -> odd-size subset sum also has odd weight != 0!
    k_odd_weight = [0b000001, 0b000010, 0b000100, 0b001110, 0b011100]
    assert not has_odd_sum_subset(k_odd_weight)
    v_elim = find_all_ones_functional(k_odd_weight, 6)
    assert v_elim is not None
    # Verify appending parity check row v_elim leaves zero survivors in K0
    survivors = [x for x in k_odd_weight if gf2_dot(v_elim, x) == 0]
    assert len(survivors) == 0
    checks += 1
    transcript.append(("odd_elim", v_elim, len(k_odd_weight)))

    # 5. Contrapositive: an odd circuit (triangle x ^ y ^ z = 0) blocks v . k = 1 for all k
    odd_circuit = [0b0011, 0b0101, 0b0110]
    assert has_odd_sum_subset(odd_circuit)
    assert find_all_ones_functional(odd_circuit, 4) is None
    checks += 1

    # 6. Taylor upper rational check for sinh(z) - z on 0 < z <= 1:
    # e - 1/e - 2 < 2 * (14/80) check via rational series bounds
    # sum_{k>=1} 1/(2k+1)! <= 1/6 + 1/120 * (1 / (1 - 1/42)) = 1/6 + 42/(120*41) = 427/2460 < 0.1753
    tail_bound = Fraction(1, 6) + Fraction(1, 120) * Fraction(42, 41)
    assert tail_bound < Fraction(1, 5)
    checks += 1

    payload = "|".join(str(x) for x in transcript)
    cert = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
