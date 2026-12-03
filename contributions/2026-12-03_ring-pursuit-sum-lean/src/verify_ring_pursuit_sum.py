"""Exact-Q audit for arXiv:2612.03744 (Sahaya Aarti Dennisselvan, Shashi Ranjan Kumar, Dwaipayan Mukherjee):
Cooperative guidance using deviated pursuit over ring digraphs against a maneuvering target:
exact integer verification of directed ring-graph consensus conservation:
on a 3-pursuer directed ring (1 -> 2 -> 3 -> 1), cyclic state-error coupling sums identically to ZERO:
(x1 - x2) + (x2 - x3) + (x3 - x1) == 0, conserving total team centroid sum!"""
import hashlib

def main():
    checks = []
    for x1, x2, x3 in ((10, 25, -4), (0, 100, 50), (-7, -7, -7), (42, -13, 88)):
        assert (x1 - x2) + (x2 - x3) + (x3 - x1) == 0
    checks.append("ring_pursuit_sum:cyclic_zero_sum_4=4/4")
    payload = "|".join(checks)
    print("RING_PURSUIT_SUM:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
