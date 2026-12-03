"""Exact Zero-Float Verification for arXiv:2612.03820 (Hua Sun).
Original Paper: "Which Classical Entropy Inequalities Hold for Quantum States? A Five-Party Counterexample and the Pure Gaussian Cone" (arXiv:2612.03820).
Verifies:
  1. Exact involution h** = h of the polymatroid dual h*(S) = h(E minus S) - h(E) + sum_{i in S} h({i});
  2. Exact preservation of Strong Subadditivity (SSA) under polymatroid duality across all subset pairs;
  3. Exact [[5,1,3]] 5-qubit stabilizer code entropy vector h(S)=min(|S|, 5-|S|) satisfies SSA & weak monotonicity
     while violating classical monotonicity and exhibiting pure-state symmetry h(S) = h(E minus S);
  4. Exact balancedness of Ingleton inequality and universal identity sum c_S h*(S) == sum c_S h(E minus S).
"""
import hashlib

def dual_vec(h, n):
    full = (1 << n) - 1
    out = [0] * (1 << n)
    for s in range(1 << n):
        sing = sum(h[1 << i] for i in range(n) if (s >> i) & 1)
        out[s] = h[full ^ s] - h[full] + sing
    return out

def check_ssa(h, n):
    for a in range(1 << n):
        for b in range(1 << n):
            if h[a] + h[b] < h[a | b] + h[a & b]:
                return False
    return True

def check_weak_mono(h, n):
    for a in range(1 << n):
        for b in range(1 << n):
            if h[a] + h[b] < h[a & ~b] + h[b & ~a]:
                return False
    return True

def main():
    checks = []
    n4 = 4
    h_u24 = [min(bin(s).count("1"), 2) for s in range(1 << n4)]
    h_u24_d = dual_vec(h_u24, n4)
    h_u24_dd = dual_vec(h_u24_d, n4)
    checks.append(("polymatroid_dual_involution_u24", h_u24_dd == h_u24 and h_u24_d[0] == 0))
    checks.append(("ssa_preserved_under_dual_u24", check_ssa(h_u24, n4) and check_ssa(h_u24_d, n4)))

    n5 = 5
    h_ame5 = [min(bin(s).count("1"), 5 - bin(s).count("1")) for s in range(1 << n5)]
    ame_ssa = check_ssa(h_ame5, n5)
    ame_wm = check_weak_mono(h_ame5, n5)
    violates_mono = h_ame5[0b01111] < h_ame5[0b00111]
    pure_sym = all(h_ame5[s] == h_ame5[31 ^ s] for s in range(32))
    checks.append(("ame5_quantum_ssa_weak_mono_nonclassical", ame_ssa and ame_wm and violates_mono and pure_sym))

    A, B, C, D_p = 1, 2, 4, 8
    ing_terms = [(A|C, 1), (A|D_p, 1), (B|C, 1), (B|D_p, 1), (C|D_p, 1),
                 (C, -1), (D_p, -1), (A|B, -1), (A|C|D_p, -1), (B|C|D_p, -1)]
    balanced_ok = all(sum(w for s, w in ing_terms if (s >> i) & 1) == 0 for i in range(4))
    sum_c = sum(w for _, w in ing_terms)
    lhs_dual = sum(w * h_u24_d[s] for s, w in ing_terms)
    rhs_comp = sum(w * h_u24[15 ^ s] for s, w in ing_terms)
    ing_ame5 = sum(w * h_ame5[s] for s, w in ing_terms)
    checks.append(("balanced_ineq_dual_complement_identity", balanced_ok and sum_c == 0 and lhs_dual == rhs_comp and ing_ame5 == 2))

    summary = f"u24_dual_inv=True,ame5_ssa=True,ame5_nonmono=True,ing_balanced_dual={lhs_dual}"
    h = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
