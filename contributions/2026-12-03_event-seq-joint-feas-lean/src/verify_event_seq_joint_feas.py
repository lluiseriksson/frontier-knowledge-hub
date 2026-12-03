"""Exact-Q audit for arXiv:2612.00667 (Colin Priest):
Joint feasibility of event-sequence statistics under count and calendar constraints:
exact finite witness proving pairwise feasibility of 3 summary constraints (A&B, A&C, B&C all satisfiable)
does NOT imply joint 3-way feasibility (A&B&C unsatisfiable) on fixed-sum nonnegative gap tuples."""
import hashlib

def main():
    checks = []
    # 3 gaps (g1, g2, g3) summing to 6 with g_i >= 0:
    # Constraint A: g1 + g2 <= 3; Constraint B: g2 + g3 <= 3; Constraint C: g1 + g3 <= 3.
    # Pairwise feasible:
    #   A & B witnessed by (3, 0, 3): 3+0<=3, 0+3<=3!
    #   A & C witnessed by (0, 3, 3): 0+3<=3, 0+3<=3!
    #   B & C witnessed by (3, 3, 0): 3+0<=3, 3+0<=3!
    # Joint A & B & C IMPOSSIBLE because summing gives 2*(g1+g2+g3) <= 9 => 12 <= 9 (contradiction!):
    wAB, wAC, wBC = (3, 0, 3), (0, 3, 3), (3, 3, 0)
    assert sum(wAB) == 6 and wAB[0]+wAB[1] <= 3 and wAB[1]+wAB[2] <= 3
    assert sum(wAC) == 6 and wAC[0]+wAC[1] <= 3 and wAC[0]+wAC[2] <= 3
    assert sum(wBC) == 6 and wBC[1]+wBC[2] <= 3 and wBC[0]+wBC[2] <= 3
    # Exhaustive check over all nonnegative integer triples summing to 6:
    joint_hits = [(a, b, 6 - a - b) for a in range(7) for b in range(7 - a)
                  if a + b <= 3 and b + (6 - a - b) <= 3 and a + (6 - a - b) <= 3]
    assert len(joint_hits) == 0
    checks.append("event_seq_joint_feas:pairwise_ok=3/3,joint_hits=0/28")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("EVENT_SEQ_JOINT_FEAS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
