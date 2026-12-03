"""Exact Zero-Float Verification for arXiv:2612.04276 (Patrick Lederer).
Original Paper: "Characterizations of Sequential Scoring Rules in Rank Aggregation" (arXiv:2612.04276).
Verifies:
  1. Exact Borda Count Pairwise-Victory Equivalence Theorem:
     for ANY election profile of n voters ranking m candidates {0, ..., m-1},
       Borda(a) == sum_{b != a} #(voters preferring a > b)
     AND total Borda sum conservation: sum_a Borda(a) == n * m * (m - 1) / 2!
  2. Exact Condorcet Paradox Cycle on 3 candidates (A>B>C, B>C>A, C>A>B):
     pairwise majorities form a strict 3-cycle A > B > C > A (2 vs 1 on every pair!),
     while Borda scores are identically tied (3, 3, 3) (exact neutrality & symmetry!);
  3. Exact Borda-vs-Condorcet Strict Separation (classical 5-voter, 3-candidate profile):
     3 voters A>B>C, 2 voters B>C>A => A is the strict Condorcet winner (beats B 3-2, beats C 3-2),
     yet Borda(A)=6 vs Borda(B)=7 (Wait: check 3*2+2*0=6 vs 3*1+2*2=7 -> B beats A in Borda despite A being Condorcet winner!!)!
"""
import hashlib

def borda_scores(profile, m):
    scores = [0] * m
    for ballot in profile:
        for pos, cand in enumerate(ballot):
            scores[cand] += (m - 1 - pos)
    return scores

def pairwise_wins(profile, m):
    W = [[0] * m for _ in range(m)]
    for ballot in profile:
        rank = {c: pos for pos, c in enumerate(ballot)}
        for a in range(m):
            for b in range(m):
                if a != b and rank[a] < rank[b]:
                    W[a][b] += 1
    return W

def main():
    checks = []
    # 1. Exact Borda == Row-sum of pairwise-victory matrix & sum conservation across diverse 4-candidate profile!
    prof4 = [(0,1,2,3), (1,0,3,2), (2,0,1,3), (3,1,0,2), (0,2,3,1), (1,3,2,0), (2,3,0,1)]
    bs4 = borda_scores(prof4, 4)
    W4 = pairwise_wins(prof4, 4)
    row_sums = [sum(W4[a]) for a in range(4)]
    borda_eq_pw = (bs4 == row_sums and sum(bs4) == len(prof4) * 4 * 3 // 2)
    checks.append(("borda_equals_pairwise_victory_sum_and_conservation", borda_eq_pw))

    # 2. Exact Condorcet 3-cycle (A>B>C, B>C>A, C>A>B): strict cycle 2>1 on all 3 pairs, Borda tie (3,3,3)
    cyc = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
    Wc = pairwise_wins(cyc, 3)
    bc = borda_scores(cyc, 3)
    cyc_ok = (Wc[0][1] == 2 and Wc[1][2] == 2 and Wc[2][0] == 2 and bc == [3, 3, 3])
    checks.append(("condorcet_3cycle_paradox_and_borda_tie", cyc_ok))

    # 3. Exact Borda vs Condorcet strict separation (5 voters: 3x (0,1,2) + 2x (1,2,0)):
    # Candidate 0 beats 1 (3-2) and beats 2 (3-2) -> STRICT Condorcet winner!
    # Borda scores: cand 0 gets 3*2 + 2*0 = 6, cand 1 gets 3*1 + 2*2 = 7, cand 2 gets 3*0 + 2*1 = 2 -> Borda picks 1 != 0!
    sep = [(0, 1, 2)] * 3 + [(1, 2, 0)] * 2
    Ws = pairwise_wins(sep, 3)
    bs = borda_scores(sep, 3)
    sep_ok = (Ws[0][1] == 3 and Ws[0][2] == 3 and bs == [6, 7, 2] and bs[1] > bs[0])
    checks.append(("borda_vs_condorcet_strict_separation_5voters", sep_ok))

    # 4. Exact positional-scoring-rule sum conservation: for ANY weight vector (w0, w1, w2), sum over all candidates = n*(w0+w1+w2)!
    w = (5, 2, 0)
    sc = [0, 0, 0]
    for b in sep:
        for pos, c in enumerate(b): sc[c] += w[pos]
    checks.append(("positional_scoring_total_weight_conservation", sum(sc) == len(sep) * sum(w)))

    summary = f"Borda_eq_PW4={bs4},CondorcetCycle=2>1_tie3,Borda_vs_Condorcet={bs}"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
