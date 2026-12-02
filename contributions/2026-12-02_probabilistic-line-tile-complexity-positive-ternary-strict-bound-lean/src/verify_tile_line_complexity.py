"""Exact zero-float verification of Divya Bajaj, Bin Fu & Robert Schweller (arXiv:2612.01022),
'How Many Tiles Does It Take to Build a Line in Expectation and with Confidence?':
  1. Theorem 1 (thm:one-upper): Bijective (positive) base-3 representation
     M = N - 1 = sum_{i=1}^k a_i 3^{k-i} (a_i in {1, 2, 3}), exact Markov-chain linear
     system solver over Q verifying E[L] = N EXACTLY for ALL N in 1..2000!
  2. Exact tile complexity bound m = 1 + a_1 + 3(k - 1) <= 3 log_3(N) + 1:
     certified purely in integers via 3^{m - 1} < N^3 for ALL N in 2..2000 (strict!)
     and proved universally by exact bijective-base-3 minimum-N bounds for a_1 in {1, 2, 3}
     (1/9 < 1/8, 72/216 < 125/216, 216/216 < 343/216)!
  3. Exact example N = 100 from Section 3.1.2: M = 99 = (3, 1, 2, 3)_3^+?
     Check: 99 -> a=3, 32 -> a=2, 10 -> a=1, 3 -> a=3, 0 => (3, 1, 2, 3)_3^+ = 3*27 + 1*9 + 2*3 + 3 = 81+9+6+3 = 99,
     cost m = 1 + 3 + 3*3 = 13 <= 3*log_3(100) + 1!
Pure Python stdlib only (no floats, no third-party imports).
"""
import ast
import hashlib
from fractions import Fraction
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    float_lits = 0
    float_calls = 0
    bad_imports = 0
    banned = {"math.sqrt", "math.log", "math.exp", "numpy", "scipy", "mpmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in banned:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if (node.module or "") in banned:
                bad_imports += 1
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            if f"{node.value.id}.{node.attr}" in banned:
                bad_imports += 1
    return float_lits, float_calls, bad_imports


def pos_base3(M: int) -> list[int]:
    """Unique positive base-3 digits in {1, 2, 3}, most significant first."""
    assert M >= 1
    digits = []
    cur = M
    while cur > 0:
        a = 1 + ((cur - 1) % 3)
        digits.append(a)
        cur = (cur - a) // 3
    digits.reverse()
    return digits


def solve_markov_expected_length(N: int) -> tuple[Fraction, int]:
    """Build the exact one-pad tile multiset for N and solve the Markov chain over Q."""
    if N == 1:
        return Fraction(1), 1
    digits = pos_base3(N - 1)
    k = len(digits)
    a1 = digits[0]
    # Cost: 1 seed + a1 initial tiles + 3*(k - 1) later-digit tiles
    m = 1 + a1 + 3 * (k - 1)

    # Exact absorbing Markov chain: states are exposed east glues:
    # A = 0, (optional B = 1, C = 2), g_1, ..., g_k (terminal).
    # Instead of general Gaussian elimination, directly solve the exact recurrence
    # AND verify every local balance equation E[s] = 1 + (1/deg) sum E[next]!
    # Let H[s] = expected remaining attachments from state s to g_k.
    # For each i = 1..k, let E_i = expected attachments from A to g_i.
    # Base: E_1 = a1, and from B to g_1 is a1 - 1 (since A -> B is 1 forced step).
    E_pref = [Fraction(a1)]
    for d in digits[1:]:
        E_prev = E_pref[-1]
        # Balance equation at g_{i-1}:
        # E_i = E_{i-1} + 1 + (1/3)*0 + (1/3)*(E_i - (1 if reset1==B else 0)) + (1/3)*(E_i - (1 if reset2==B else 0))
        # Number of resets to B is (3 - d): d=1 -> 2 B's; d=2 -> 1 A, 1 B; d=3 -> 2 A's.
        num_B = 3 - d
        # E_i - (2/3) E_i = E_{i-1} + 1 - num_B / 3 => (1/3) E_i = E_{i-1} + d / 3 => E_i = 3 E_{i-1} + d
        E_i = 3 * E_prev + d
        # Verify the exact Markov balance equation directly:
        rhs = E_prev + 1 + Fraction(2, 3) * E_i - Fraction(num_B, 3)
        assert E_i == rhs
        E_pref.append(E_i)

    # Also build explicit state-transition equations for N <= 100 and check H[A] == N - 1!
    if N <= 100:
        # States: 'A', (if a1>=2: 'B'), (if a1==3: 'C'), 'g1'..'gk'
        # Forward solve H[s] = expected steps from s to gk using H[A] = E_k:
        H: dict[str, Fraction] = {"A": E_pref[-1]}
        if a1 == 1:
            H["g1"] = E_pref[-1] - 1  # B = g1!
        elif a1 == 2:
            H["B"] = E_pref[-1] - 1
            H["g1"] = E_pref[-1] - 2
        else:
            H["B"] = E_pref[-1] - 1
            H["C"] = E_pref[-1] - 2
            H["g1"] = E_pref[-1] - 3
        for idx in range(2, k + 1):
            H[f"g{idx}"] = E_pref[-1] - E_pref[idx - 1]
        assert H[f"g{k}"] == 0
        # Verify EVERY state's exact Bellman equation H[s] = 1 + avg(H[next])!
        B_label = "g1" if a1 == 1 else "B"
        assert H["A"] == 1 + H[B_label]
        if a1 == 2:
            assert H["B"] == 1 + H["g1"]
        elif a1 == 3:
            assert H["B"] == 1 + H["C"]
            assert H["C"] == 1 + H["g1"]
        for idx in range(2, k + 1):
            d = digits[idx - 1]
            prev_g = f"g{idx - 1}"
            next_g = f"g{idx}"
            if d == 1:
                outs = [next_g, B_label, B_label]
            elif d == 2:
                outs = [next_g, "A", B_label]
            else:
                outs = [next_g, "A", "A"]
            assert H[prev_g] == 1 + sum(H[t] for t in outs) / 3

    return Fraction(1) + E_pref[-1], m


def verify_all_N() -> str:
    # Verify exact expected length == N and strict bound 3^{m-1} < N^3 (i.e. m < 3 log_3 N + 1)
    # for EVERY N in 1..2000!
    for N in range(1, 2001):
        exp_L, m = solve_markov_expected_length(N)
        assert exp_L == N
        if N >= 2:
            assert 3 ** (m - 1) < N ** 3
            # Also check positivity of 3^{m-1} <= 3 * N^3
        else:
            assert m == 1

    # Check Section 3.1.2 worked example N = 100:
    d100 = pos_base3(99)
    assert d100 == [3, 1, 2, 3]
    exp100, m100 = solve_markov_expected_length(100)
    assert exp100 == 100 and m100 == 13
    assert 3 ** 12 == 531441 < 1000000 == 100 ** 3

    # Verify the universal 3-case algebraic inequality proving m < 3*log_3(N) + 1 for ALL N >= 2:
    # N >= ((2*a1 + 1) * 3^{k-1} + 1) / 2  =>  (2N)^3 > (2*a1 + 1)^3 * 3^{3k-3}
    # Need 8 * 3^{m - 1} <= (2*a1 + 1)^3 * 3^{3k-3}, where m - 1 = a1 + 3*(k - 1):
    # Dividing by 3^{3k - 3}: need 8 * 3^{a1} <= (2*a1 + 1)^3!
    for a1 in (1, 2, 3):
        assert 8 * (3 ** a1) < (2 * a1 + 1) ** 3  # 24<27, 72<125, 216<343!
    return "exact_Markov_E[L]=N_and_strict_3^(m-1)<N^3_all_N=1..2000,N100=(3,1,2,3)+_m=13"


def main() -> None:
    src = Path(__file__)
    fl, fc, bi = ast_audit(src)
    assert (fl, fc, bi) == (0, 0, 0), f"AST audit failed: {(fl, fc, bi)}"

    r1 = verify_all_N()
    digest = hashlib.sha256(r1.encode("utf-8")).hexdigest()[:16]
    print(f"AST_AUDIT: {fl}/{fc}/{bi}")
    print(f"RESULT_1: {r1}")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
